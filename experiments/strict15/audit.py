"""Independent primal reconstruction of the strict 15-face input catalogue.

Run from any directory. The only invocation of the legacy generator is for
replaying the input sample. Reconstruction and cycle comparisons do not call it.
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXP = HERE.parent
SOURCE = EXP / "topology" / "large.json"
MODELS = EXP / "surfaces" / "models"
DIGITS = "0123456789abcde"
# The notebook also records the Windows checkout digest (CRLF). Pin the Git
# blob after LF normalization, so the same certificate works on both systems.
EXPECTED = "5e42fe5f21782efc8305cc225a7a0727c8941b815e8924c59f4076bba6b68244"


def unique(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("duplicate key")
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inputs():
    source = SOURCE.read_bytes().replace(b"\r\n", b"\n")
    require(hashlib.sha256(source).hexdigest() == EXPECTED, "input digest")
    data = json.loads(source, object_pairs_hook=unique)
    sample = data["sample15"]
    require((sample["labelled"], sample["classes"], len(sample["maps"])) ==
            (60, 16, 16), "input counts")
    return sample


def model_words(name):
    """Use face incidence in the two controls; vertex names are opaque."""
    model = json.loads((MODELS / (name + ".json")).read_text(encoding="utf8"),
                       object_pairs_hook=unique)
    labels = sorted(model["faces"])
    incidence = {v: "" for v in model["vertices"]}
    for index, key in enumerate(labels):
        for v in model["faces"][key]:
            incidence[v] += DIGITS[index]
    return len(labels), " ".join(sorted(incidence.values())), {
        DIGITS[i]: [incidence[v] for v in model["faces"][key]]
        for i, key in enumerate(labels)
    }


def pairs(row):
    return zip(row, row[1:] + row[:1])


def undirected(row):
    """Canonical cyclic word allowing reversal, with distinct entries."""
    j = row.index(min(row))
    t = row[j:] + row[:j]
    return min(t, t[:1] + t[:0:-1])


def reconstruct(n, word):
    """Recover polygons directly as cycles of vertex triples with a fixed letter."""
    faces = DIGITS[:n]
    vertices = word.split()
    require(len(vertices) == len(set(vertices)), "repeated vertex")
    edges = {"".join(p): [] for p in combinations(faces, 2)}
    for t in vertices:
        require(len(t) == len(set(t)) == 3 and set(t) <= set(faces) and
                t == "".join(sorted(t)), "invalid triple")
        for a, b in combinations(t, 2):
            edges[a + b].append(t)
    require(all(len(set(e)) == 2 for e in edges.values()), "edge endpoints")
    adjacent = {v: set() for v in vertices}
    for v, w in edges.values():
        adjacent[v].add(w)
        adjacent[w].add(v)
    require(all(len(s) == 3 for s in adjacent.values()), "not cubic")
    seen, todo = set(), [vertices[0]]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adjacent[v] - seen)
    require(len(seen) == len(vertices), "disconnected graph")
    cycles = {}
    for f in faces:
        row = sorted(t for t in vertices if f in t)
        require(len(row) == n - 1, "wrong boundary size")
        G = {v: sorted(w for w in adjacent[v] if f in w) for v in row}
        require(all(len(s) == 2 for s in G.values()), "bad link")
        walk = [row[0], G[row[0]][0]]
        while True:
            prev, v = walk[-2:]
            w, = [x for x in G[v] if x != prev]
            if w == walk[0]:
                break
            require(w not in walk, "repeated vertex on boundary")
            walk.append(w)
        require(set(walk) == set(row), "multiple boundary cycles")
        cycles[f] = walk
    # Propagate the direction of face 0 on each shared edge to every other
    # polygon, then independently check edges that do not touch face 0.
    for f in faces[1:]:
        a, b = edges["0" + f]
        if ((a, b) in pairs(cycles["0"])) == ((a, b) in pairs(cycles[f])):
            cycles[f] = cycles[f][:1] + cycles[f][:0:-1]
    oriented = Counter()
    turns = defaultdict(set)
    neighbors = {}
    for f, row in cycles.items():
        labels = []
        for v, w in pairs(row):
            h, = (set(v) & set(w)) - {f}
            labels.append(h)
            oriented[v, w] += 1
        require(set(labels) == set(faces) - {f}, "not all neighbors")
        neighbors[f] = "".join(labels)
        for j, v in enumerate(row):
            # In the link of v this sector connects two of its three edges.
            turns[v].add(frozenset((row[j-1], row[(j+1) % len(row)])))
    for v, w in edges.values():
        require(oriented[v, w] == oriented[w, v] == 1, "orientation mismatch")
    for v in vertices:
        require(turns[v] == set(map(frozenset, combinations(adjacent[v], 2))),
                "vertex link is not a triangle")
    chi = len(vertices) - len(edges) + n
    require(chi <= 2 and chi % 2 == 0, "Euler characteristic")
    return dict(V=len(vertices), E=len(edges), F=n, chi=chi, genus=1-chi//2,
                faces=cycles, neighbors=neighbors)


def code(neighbors):
    """Serialize all face links after normalizing a chosen flag.

    Any isomorphism sends one polygon to a polygon and its ordered boundary
    to one of the two cyclic orders. A root face, starting neighbor and
    direction determine all labels since every pair shares exactly one edge.
    The minimum record retains every link, hence also every vertex triple.
    """
    def words():
        for f, row in neighbors.items():
            for d in (row, row[::-1]):
                for i in range(len(row)):
                    lab = f + d[i:] + d[:i]
                    to = str.maketrans(lab, DIGITS[:len(lab)])
                    yield "/".join(undirected(neighbors[h].translate(to))
                                   for h in lab), lab
    records = list(words())
    minimum = min(k for k, _ in records)
    labels = [p for k, p in records if k == minimum]
    return minimum, labels


def run():
    sample = inputs()
    controls = {}
    for name in ("tetrahedron", "szilassi"):
        n, word, original = model_words(name)
        data = reconstruct(n, word)
        require(all(undirected(data["faces"][k]) == undirected(row)
                    for k, row in original.items()), "control cycle")
        controls[name] = {k: data[k] for k in ("V", "E", "F", "genus")}
    entries, codes = [], set()
    for i, (word, order) in enumerate(sample["maps"].items(), 1):
        m = reconstruct(15, word)
        require([m[k] for k in ("V", "E", "F", "chi", "genus")] ==
                [70, 105, 15, -20, 11], "invariants")
        canonical, labels = code(m["neighbors"])
        require(canonical not in codes, "isomorphic input maps")
        codes.add(canonical)
        require(len(labels) == order, "different automorphism count")
        # A nontrivial, nonduplicating substitution at exactly one vertex.
        bad = word.split()
        bad[0] = next("".join(c) for c in combinations(DIGITS, 3)
                      if "".join(c) not in bad)
        try:
            reconstruct(15, " ".join(bad))
        except ValueError as exc:
            require(str(exc) == "edge endpoints", "unexpected rejection")
        else:
            raise ValueError("altered triple passed")
        entries.append(dict(id=i, word=word, canonicalLinks=canonical,
                            minimizingFlags=labels, rejectedChange=bad[0], **m))
    return dict(inputSha256LF=EXPECTED, controls=controls, maps=entries)


def replay():
    sys.path.insert(0, str(EXP / "topology"))
    import large
    require(large.run() == json.loads(SOURCE.read_bytes(), object_pairs_hook=unique),
            "legacy replay differs")


if __name__ == "__main__":
    replay()
    print(json.dumps(run(), sort_keys=True, indent=2))
