"""Reproduce the sample15 identifications by propagation across dual edges.

Run with python -B experiments/strict15/transport.py. The only imported part of
the original enumeration is the stream of labelled inputs. A permutation p
maps source face i to target face p[i]. All face labels are zero-based, but
input and sample numbers start at 1 in the order of the generator and JSON.
"""

import hashlib
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations, islice, permutations
from pathlib import Path


EXPERIMENTS = Path(__file__).resolve().parents[1]
CATALOG = EXPERIMENTS / "topology" / "large.json"


def check(condition, message):
    if not condition:
        raise ValueError(message)


def image(triangles, p):
    return {tuple(sorted((p[i], p[j], p[k]))) for i, j, k in triangles}


class Dual:
    """Unoriented triangles with connected adjacency and two per edge."""

    def __init__(self, n, rows):
        self.n = n
        self.triangles = tuple(sorted(tuple(sorted(t)) for t in rows))
        check(len(set(self.triangles)) == len(self.triangles), "duplicate triple")
        thirds = defaultdict(list)
        for a, b, c in self.triangles:
            check(0 <= a < b < c < n, "invalid triple")
            for i, j, k in ((a, b, c), (a, c, b), (b, c, a)):
                thirds[i, j].append(k)

        # A pair supports two triangles. XOR with either opposite vertex
        # gives the opposite vertex of the other triangle.
        self.switch = [[0] * n for _ in range(n)]
        for i, j in combinations(range(n), 2):
            check(len(thirds[i, j]) == 2, "wrong multiplicity")
            u, v = thirds[i, j]
            self.switch[i][j] = self.switch[j][i] = u ^ v

        self.root = self.triangles[0]
        self.steps = []
        seen, stack = {self.root}, [self.root]
        while stack:
            a, b, c = stack.pop()
            for i, j, k in ((a, b, c), (a, c, b), (b, c, a)):
                other = self.switch[i][j] ^ k
                tri = tuple(sorted((i, j, other)))
                if tri not in seen:
                    self.steps.append((i, j, k, other))
                    seen.add(tri)
                    stack.append(tri)
        check(seen == set(self.triangles), "disconnected triangle adjacency")


def transports(source, target):
    """Every isomorphism maps the root to one of 6T ordered triangles.

    Each successive adjacent triangle then has a unique forced image because
    the other side of a shared edge is unique. The spanning traversal reaches
    every triangle. Both orientations of the surface are allowed.
    """
    check(source.n == target.n, "different sizes")
    across = target.switch
    for tri in target.triangles:
        for seed in permutations(tri):
            p = [-1] * source.n
            p[source.root[0]], p[source.root[1]], p[source.root[2]] = seed
            used = set(seed)
            for i, j, k, other in source.steps:
                forced = across[p[i]][p[j]] ^ p[k]
                if p[other] == -1:
                    if forced in used:
                        break
                    p[other] = forced
                    used.add(forced)
                elif p[other] != forced:
                    break
            else:
                check(sorted(p) == list(range(source.n)), "non-bijection")
                check(image(source.triangles, p) == set(target.triangles),
                      "triangle image mismatch")
                yield tuple(p)


def action(group, cells, ordered=False):
    """Count orbits and the stabilizer orders of individual cells."""
    remaining = set(cells)
    orbits, stabilizers = Counter(), Counter()
    while remaining:
        cell = min(remaining)
        images = [tuple(p[i] for i in cell) for p in group]
        if not ordered:
            images = [tuple(sorted(t)) for t in images]
        orbit = set(images)
        stabilizer = images.count(cell)
        check(orbit <= remaining and len(orbit) * stabilizer == len(group),
              "inconsistent group action")
        remaining -= orbit
        orbits[len(orbit)] += 1
        stabilizers[stabilizer] += len(orbit)
    return dict(orbits=sum(orbits.values()), orbitsBySize=dict(orbits),
                cellsByStabilizerOrder=dict(stabilizers))


def inspect(number, dual, expected_order):
    group = sorted(transports(dual, dual))
    check(len(group) == len(set(group)) == expected_order, "group order")
    check(all(tuple(p[i] for i in q) in group for p in group for q in group),
          "composition not closed")
    # Reverse the input sequence and each triangle while renaming all faces.
    rename = tuple((7 * i + 3) % dual.n for i in range(dual.n))
    changed = Dual(dual.n, [[rename[i] for i in reversed(t)]
                            for t in reversed(dual.triangles)])
    check(set(transports(dual, changed)) ==
          {tuple(rename[i] for i in p) for p in group}, "relabelled control")
    flags = (flag for t in dual.triangles for flag in permutations(t))
    return dict(
        scheme=number, order=len(group), automorphisms=group,
        faces=action(group, combinations(range(dual.n), 1)),
        edges=action(group, combinations(range(dual.n), 2)),
        vertices=action(group, dual.triangles),
        flags=action(group, flags, ordered=True),
    )


def controls():
    results = {}
    for name in ("tetrahedron", "szilassi"):
        path = EXPERIMENTS / "surfaces" / "models" / (name + ".json")
        model = json.loads(path.read_text(encoding="utf8"))
        faces = list(model["faces"].values())
        dual = Dual(len(faces), [[i for i, f in enumerate(faces) if v in f]
                                for v in model["vertices"]])
        target = set(dual.triangles)
        brute = {p for p in permutations(range(dual.n))
                 if image(dual.triangles, p) == target}
        check(set(transports(dual, dual)) == brute, name + " permutation audit")
        results[name] = len(brute)
    return results


def run():
    # Keep the original data source isolated from the isomorphism algorithm.
    if __package__:
        from ..topology.large import cyclic15
    else:
        sys.path.insert(0, str(EXPERIMENTS / "topology"))
        from large import cyclic15

    raw = CATALOG.read_bytes().replace(b"\r\n", b"\n")
    sample = json.loads(raw)["sample15"]
    maps = sample["maps"]
    check(sample["classes"] == len(maps) == 16 and sample["labelled"] == 60,
          "unexpected sample size")
    catalog = [Dual(15, [tuple(int(c, 16) for c in tri) for tri in word.split()])
               for word in maps]
    comparison = controls()
    damaged = list(catalog[0].triangles)
    damaged[0] = next(t for t in combinations(range(15), 3) if t not in damaged)
    try:
        Dual(15, damaged)
    except ValueError as exc:
        check(str(exc) == "wrong multiplicity", "unexpected rejection")
        comparison["replacedTriple"] = str(exc)
    else:
        raise ValueError("damaged control accepted")

    pairs = 0
    for a, b in combinations(catalog, 2):
        check(not list(transports(a, b)), "isomorphic catalog entries")
        pairs += 1
    groups = [inspect(i, dual, order)
              for i, (dual, order) in enumerate(zip(catalog, maps.values()), 1)]
    witnesses = []
    counts = [0] * len(catalog)
    for number, rows in enumerate(islice(cyclic15(), 60), 1):
        source = Dual(15, rows)
        matches = [(s, p) for s, d in enumerate(catalog) for p in transports(source, d)]
        check(len({s for s, _ in matches}) == 1, f"ambiguous or missing input {number}")
        s, p = min(matches)
        check(len(matches) == groups[s]["order"], "wrong number of transports")
        counts[s] += 1
        witnesses.append(dict(input=number, scheme=s + 1, permutation=p))
    check(len(witnesses) == 60 and all(counts), "incomplete sample coverage")
    return dict(catalogSHA256=hashlib.sha256(raw).hexdigest(),
                controls=comparison, pairsChecked=pairs, inputsPerScheme=counts,
                groups=groups, witnesses=witnesses)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, separators=(",", ":")))
