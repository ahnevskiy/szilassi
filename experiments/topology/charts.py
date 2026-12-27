"""Check necessary conditions on the six supporting planes of a torus."""

from collections import Counter
from itertools import combinations, permutations

if __package__:
    from .small import scan
else:
    from small import scan

FACES = set(range(6))


def representatives(rows):
    # All pairs of endpoints here share exactly two faces. A labelled
    # incidence set and the list of segments determine the whole map.
    def key(vertices, edges, p):
        mapped = [tuple(sorted(p[f] for f in v)) for v in vertices]
        return tuple(sorted(tuple(sorted((mapped[i], mapped[j]))) for _, i, j in edges))

    seen = set()
    for vertices, edges, _ in rows:
        assert all(len(set(vertices[u]) & set(vertices[v])) == 2 for _, u, v in edges)
        if key(vertices, edges, range(6)) in seen:
            continue
        yield vertices, edges
        for p in permutations(range(6)):
            seen.add(key(vertices, edges, p))


def partitions(blocks):
    if not blocks:
        yield ()
        return
    head, *tail = blocks
    for parts in partitions(tail):
        yield (head,) + parts
        for i, part in enumerate(parts):
            yield parts[:i] + (tuple(sorted(head + part)),) + parts[i + 1 :]


def directions(vertices):
    blocks = [tuple(sorted(FACES - set(v))) for v in vertices if len(v) == 4]
    assert all(len(v) in (3, 4) for v in vertices)
    rest = FACES.difference(*blocks)
    assert len(rest) + 2 * len(blocks) == 6
    blocks.extend((i,) for i in sorted(rest))
    for parts in partitions(blocks):
        if len(parts) < 2:
            continue
        # The complement of each vertex triple has rank two in the Gale dual.
        if any(
            (FACES - set(t)) <= set(part)
            for v in vertices
            for t in combinations(v, 3)
            for part in parts
        ):
            continue
        # Different labelled points cannot solve the same rank-three system.
        if any(
            len({s for s in parts if set(s) & (FACES - (set(u) | set(v)))}) < 2
            for u, v in combinations(vertices, 2)
            if len(set(u) | set(v)) == 4
        ):
            continue
        for perm in permutations(parts[1:]):
            if len(perm) == 1 or perm[0] < perm[-1]:
                yield {
                    i: k for k, block in enumerate((parts[0],) + perm) for i in block
                }


def evaluations(vertices, rank):
    """Represent a homogeneous vertex by any three of its incident rows."""
    for v in vertices:

        def evaluate(f):
            if f in v:
                return 0
            first = (*v[:3], f)
            i, j = sorted(FACES - set(first))
            order = (*first, i, j)
            parity = sum(a > b for a, b in combinations(order, 2)) % 2
            return (-1 if parity else 1) * ((rank[j] > rank[i]) - (rank[j] < rank[i]))

        yield [evaluate(f) for f in sorted(FACES)]


def filters(vertices, edges, signs, counts):
    # One bit per affine patch candidate. The sign of vertex zero is fixed.
    size = 1 << (len(vertices) - 1)
    allbits = (1 << size) - 1
    pos = [allbits]
    for i in range(len(vertices) - 1):
        block = 1 << i
        pos.append(allbits // ((1 << block) + 1))

    def plus(i, f):
        assert signs[i][f]
        return pos[i] if signs[i][f] > 0 else allbits ^ pos[i]

    valid = allbits
    counts["charts"] += size
    for (f, g), i, j in edges:
        a = next(iter(set(vertices[i]) - {f, g}))
        b = next(iter(set(vertices[j]) - {f, g}))
        for t, v in enumerate(vertices):
            if t not in (i, j) and not signs[t][f] and not signs[t][g]:
                # A labelled vertex cannot lie in the open edge ij.
                valid &= (plus(t, a) ^ plus(j, a)) | (plus(t, b) ^ plus(i, b))
    counts["no_overlap"] += valid.bit_count()
    for (p, i, j), (q, k, l) in combinations(edges, 2):
        if len({i, j, k, l}) != 4 or len(set(p) & set(q)) != 1:
            continue
        (f,) = set(p) - set(q)
        (g,) = set(q) - set(p)
        if signs[k][f] and signs[l][f] and signs[i][g] and signs[j][g]:
            valid &= ~((plus(k, f) ^ plus(l, f)) & (plus(i, g) ^ plus(j, g)))
    counts["simple"] += valid.bit_count()
    return valid, plus


def between_check(vertices, values):
    for a, b in combinations(range(6), 2):
        on = [i for i, row in enumerate(values) if not row[a] and not row[b]]
        for tri in combinations(on, 3):
            between = 0
            for i in tri:
                j, k = set(tri) - {i}
                f = next(f for f in vertices[i] if values[j][f] and values[k][f])
                between += values[j][f] * values[k][f] < 0
            if between != 1:
                return False
    return True


def count_orders(vertices, signs, valid, plus, counts):
    while valid:
        bit = valid & -valid
        valid ^= bit
        values = [
            [
                0 if not x else (abs(x) if plus(i, f) & bit else -abs(x))
                for f, x in enumerate(row)
            ]
            for i, row in enumerate(signs)
        ]
        if not between_check(vertices, values):
            continue
        counts["line"] += 1


def enumerate_models():
    for d in range(4):
        counts, rows = scan(6, d)
        counts["line"] = 0
        atlas = []
        for vertices, edges in representatives(rows):
            counts["types"] += 1
            case = Counter()
            for rank in directions(vertices):
                case["orders"] += 1
                signs = list(evaluations(vertices, rank))
                valid, plus = filters(vertices, edges, signs, case)
                count_orders(vertices, signs, valid, plus, case)
            counts.update(case)
            atlas.append(dict(vertices=vertices, edges=edges, counts=dict(case)))
        yield dict(double=d, counts=dict(counts), atlas=atlas)


if __name__ == "__main__":
    import json
    import sys
    from pathlib import Path

    rows = list(enumerate_models())
    for row in rows:
        print(row["double"], row["counts"])
    data = json.dumps(rows, separators=(",", ":"), sort_keys=True) + "\n"
    path = Path(__file__).with_name("six.json")
    if sys.argv[1:] == ["--write"]:
        path.write_text(data, encoding="utf8")
    elif data != path.read_text("utf8"):
        raise SystemExit("Results differ")
