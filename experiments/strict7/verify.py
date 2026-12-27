"""Independent finite check of the seven-face case. Only the Python stdlib."""

import argparse
import json
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def subsets(text, size):
    return ["".join(t) for t in combinations(text, size)]


FACES = "0123456"
PAIRS = subsets(FACES, 2)
TRIPLES = subsets(FACES, 3)
QUADS = subsets(FACES, 4)
FIXED = subsets("01234", 4) + ["0125", "0126"]
FREE = [q for q in QUADS if q not in FIXED]
A = sorted("012 023 034 045 056 016 124 135 136 145 235 246 256 346".split())
CERT = Path(__file__).with_name("certificates.json")


def cycles(vertices):
    """The boundary of face f is the cycle through the six triples containing f."""
    loops = {}
    for f in FACES:
        incident = sorted(v for v in vertices if f in v)
        require(len(incident) == 6, "wrong face size")
        adj = {v: [w for w in incident if len(set(v) & set(w)) == 2]
               for v in incident}
        require(all(len(row) == 2 for row in adj.values()), "wrong degree")
        first = incident[0]
        chain = [first, adj[first][0]]
        while True:
            nxt, = [v for v in adj[chain[-1]] if v != chain[-2]]
            if nxt == first:
                break
            require(nxt not in chain, "cycle repeats")
            chain.append(nxt)
        require(len(chain) == 6, "disconnected link")
        loops[f] = chain
    return loops


def gluings():
    """Exhaust the twofold covers of all 21 pairs without pinning a first face."""
    incident = {p: [v for v in TRIPLES if set(p) <= set(v)] for p in PAIRS}
    edges = {v: subsets(v, 2) for v in TRIPLES}

    def visit(chosen, left):
        if not any(left.values()):
            yield tuple(sorted(chosen))
            return
        edge = next(p for p in PAIRS if left[p])
        candidates = [v for v in incident[edge] if v not in chosen
                      and all(left[p] for p in edges[v])]
        for add in combinations(candidates, left[edge]):
            new = left.copy()
            for v in add:
                for p in edges[v]:
                    new[p] -= 1
            if min(new.values()) >= 0:
                yield from visit(chosen.union(add), new)

    covers = set(visit(set(), dict.fromkeys(PAIRS, 2)))
    for cover in covers:
        cycles(cover)
    orbit = set()
    for perm in permutations(FACES):
        table = str.maketrans(FACES, "".join(perm))
        orbit.add(tuple(sorted("".join(sorted(v.translate(table))) for v in A)))
    require(orbit == covers, "not a single orbit of A")
    ring = set("012 023 034 045 056 016".split())
    return {"labelled": len(covers), "orbits": 1,
            "fixed_cycle": sorted(" ".join(sorted(set(c) - ring))
                                  for c in covers if ring <= set(c))}


LOOPS = cycles(A)
NEIGHBORS = {v: [u for u in A if len(set(v) & set(u)) == 2] for v in A}


def parity(word):
    return sum(a > b for a, b in combinations(word, 2)) % 2


def bit_columns(n):
    """Bit k of column i is bit i of assignment k. Set bit denotes negative."""
    full = (1 << (1 << n)) - 1
    columns = []
    for i in range(n):
        step = 1 << i
        row = ((1 << step) - 1) << step
        while step * 2 < 1 << n:
            step *= 2
            row |= row << step
        columns.append(row)
    return full, columns


def indices(mask):
    while mask:
        lsb = mask & -mask
        yield lsb.bit_length() - 1
        mask ^= lsb


def relations():
    for pair in PAIRS:
        rest = "".join(i for i in FACES if i not in pair)
        for a, b, c, d in combinations(rest, 4):
            terms = []
            for x, y in ((a+b, c+d), (a+c, b+d), (a+d, b+c)):
                # Sorting the two brackets costs the same parity in all terms.
                h, k = pair + x, pair + y
                terms.append(("".join(sorted(h)), "".join(sorted(k)), parity(h)^parity(k)))
            require(len({t[2] for t in terms}) == 1, "ordering of minors")
            yield tuple(z for term in terms for z in term[:2])


def gp_assignments(width=17):
    """Full truth tables in chunks. No realizability oracle or pruning assumptions."""
    full, low = bit_columns(width)
    high = FREE[width:]
    variables = dict.fromkeys(FIXED, 0)
    variables.update(zip(FREE, low))
    rel = list(relations())
    require(len(rel) == 105, "number of relations")
    for prefix in range(1 << len(high)):
        for i, q in enumerate(high):
            variables[q] = full if (prefix >> i) & 1 else 0
        possible = full
        for a, b, c, d, e, f in rel:
            x = variables[a] ^ variables[b]
            y = variables[c] ^ variables[d] ^ full  # the middle product is negated
            z = variables[e] ^ variables[f]
            possible &= (x ^ y) | (x ^ z)
            if not possible:
                break
        for suffix in indices(possible):
            assignment = (prefix << width) | suffix
            signs = dict.fromkeys(FIXED, 0)
            signs.update((q, (assignment >> i) & 1) for i, q in enumerate(FREE))
            yield signs


def side(minors, normals, vertex, plane):
    """Return sign of F_plane(vertex) as -1, 0 or +1."""
    if plane in vertex:
        return 0
    q = vertex + plane
    bit = minors["".join(sorted(q))] ^ parity(q) ^ normals[vertex]
    return 1 - 2*bit


def other_plane(f, a, b):
    g, = (set(a) & set(b)) - {f}
    return g


def crossing_masks():
    """Precompute the four possible truth tables for each forbidden crossing."""
    full, d = bit_columns(len(A)-1)
    column = dict(zip(A, [0] + d))

    def separated(f, a, b, u, v):
        g = other_plane(f, a, b)
        left, right = u+g, v+g
        require(g not in u+v, "nonincident edge has an endpoint on that line")
        mask = column[u] ^ column[v]
        if parity(left) != parity(right):
            mask ^= full
        return "".join(sorted(left)), "".join(sorted(right)), mask

    checks = []
    for f, loop in LOOPS.items():
        edges = list(zip(loop, loop[1:] + loop[:1]))
        for (a, b), (u, v) in combinations(edges, 2):
            if len({a, b, u, v}) < 4:
                continue
            p, q, first = separated(f, a, b, u, v)
            r, s, second = separated(f, u, v, a, b)
            ok = tuple(full ^ (x & y) for x in (first, full^first)
                       for y in (second, full^second))
            checks.append((p, q, r, s, ok))
    require(len(checks) == 63, "number of crossings")
    return full, checks


def admissible_normals(minors, masks):
    possible, checks = masks
    for p, q, r, s, ok in checks:
        possible &= ok[2*(minors[p]^minors[q]) + (minors[r]^minors[s])]
        if not possible:
            break
    for value in indices(possible):
        yield {v: ((value << 1) >> i) & 1 for i, v in enumerate(A)}


def turns(minors, normals):
    """Partition each hexagon's corners by their relative turning signs."""
    groups = {}
    for f, loop in LOOPS.items():
        part = [[], []]
        bit = 0
        for i, b in enumerate(loop):
            part[bit].append(b)
            a, c, d = loop[i-1], loop[(i+1)%6], loop[(i+2)%6]
            g = other_plane(f, b, c)
            bit ^= side(minors, normals, a, g) != side(minors, normals, d, g)
        require(bit == 0, "inconsistent turn parity")
        groups[f] = min(part, key=len)
    return groups


def certificate(minors, normals, groups):
    negative = sorted(v for row in groups.values() for v in row)
    require(len(set(negative)) == len(negative) == 8, "overlapping reflex corners")
    positive = sorted(set(A) - set(negative))
    witnesses = []
    for v in positive:
        adjacent = NEIGHBORS[v]
        for w in A:
            if w == v:
                continue
            signs = []
            for u in adjacent:
                f, = set(v) - set(u)
                signs.append(side(minors, normals, w, f) * side(minors, normals, u, f))
            if max(signs) <= 0:
                require(min(signs) == -1, "w coincides with v")
                witnesses.append({"v": v, "w": w, "neighbors": adjacent,
                                  "coefficient_signs": signs})
                break
    require(len(witnesses) == 2, "wrong witness count")
    return {"brackets": "".join("+-"[minors[q]] for q in QUADS),
            "normals": "".join("+-"[normals[v]] for v in A),
            "reflex_by_face": groups, "positive": positive,
            "nonextreme": witnesses,
            "extreme_candidates": sorted(set(positive) - {x["v"] for x in witnesses})}


def compute():
    gluing = gluings()
    require(all(any(set(v) <= set(q) for v in A) for q in QUADS),
            "uncovered quadruple")
    masks = crossing_masks()
    histogram = Counter()
    survivors = []
    gp = 0
    for minors in gp_assignments():
        gp += 1
        for normals in admissible_normals(minors, masks):
            groups = turns(minors, normals)
            profile = tuple(sorted(map(len, groups.values())))
            histogram[profile] += 1
            if sum(profile) <= len(A)-4:
                require(max(profile) < 3, "ambiguous reflex group for a survivor")
                survivors.append(certificate(minors, normals, groups))
    survivors.sort(key=lambda c: (c["brackets"], c["normals"]))
    return {"format": "strict7-1", "gluings": gluing, "face_cycles": LOOPS,
            "bracket_order": QUADS, "normal_order": A, "fixed_positive": FIXED,
            "counts": {"gp": gp, "simple_faces": sum(histogram.values()),
                       "bound": len(survivors)},
            "profiles": {"".join(map(str, k)): v for k, v in sorted(histogram.items())},
            "cases": survivors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate certificates.json")
    args = parser.parse_args()
    data = compute()
    require(data["counts"] == {"gp": 27240, "simple_faces": 2758, "bound": 21},
            data["counts"])
    if args.write:
        CERT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8", newline="\n")
    else:
        require(json.loads(CERT.read_text(encoding="utf-8")) == data, "certificate mismatch")
    print("Gluings", data["gluings"])
    print("Counts", data["counts"])
    print("Profiles", data["profiles"])
    print("Witnesses", sum(len(c["nonextreme"]) for c in data["cases"]))


if __name__ == "__main__":
    main()
