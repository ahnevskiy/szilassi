"""Recover face simplicity and closed pairwise sections from signs, no coordinates.
Run after verify_rup.py. Optional --strip compares the Röst–Vígh family.
"""

import json
import sys
from collections import Counter
from itertools import combinations as choose

from formula import HERE, data

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def orient(chars):
    assert set(chars) == {"+", "-"} and len(chars) == 126
    by_key = dict(zip(choose(range(9), 4), [1 if c == "+" else -1 for c in chars]))

    def B(*t):
        return (-1) ** sum(a > b for a, b in choose(t, 2)) * by_key[tuple(sorted(t))]

    def D(i, j, k):
        return B(i, j, k, 8)

    def S(t, h):
        return 0 if h in t else B(*t, h) * D(*t)

    return B, D, S


def normalize(key, chars):
    faces, tri, _ = data(key)
    B, D, S = orient(chars)
    row = [S(tri[next(v for v in tri if f not in tri[v])], f) for f in range(8)] + [1]

    def scale(t):
        result = B(*t)
        for k in t:
            result *= row[k]
        return result

    orientation = scale((*tri[1], 8))
    return "".join(
        "+" if orientation * scale(t) > 0 else "-" for t in choose(range(9), 4)
    )


def reconstruct(key, chars):
    faces, tri, _ = data(key)
    B, D, S = orient(chars)

    def side(v, i):
        return S(tri[v], i)

    def label(v, i, j):
        (k,) = set(tri[v]) - {i, j}
        return k

    def line(i, j):
        return tuple(sorted((i, j)))

    order = {}
    for i, j in choose(range(8), 2):
        others = [x for x in range(8) if x not in (i, j)]
        ranks = {
            k: sum(S((i, j, k), l) * D(i, j, l) > 0 for l in others if l != k)
            for k in others
        }
        assert sorted(ranks.values()) == list(range(6))
        order[i, j] = ranks
    edges = {}
    for i, face in enumerate(faces):
        edges[i] = []
        for v, w in zip(face, face[1:] + face[:1]):
            (j,) = (set(tri[v]) & set(tri[w])) - {i}
            a, b = order[line(i, j)][label(v, i, j)], order[line(i, j)][label(w, i, j)]
            assert a != b
            edges[i].append((v, w, j, min(a, b), max(a, b)))
        for (u, v, g, a, b), (w, z, h, c, d) in choose(edges[i], 2):
            adjacent = bool({u, v} & {w, z})
            if g == h:
                assert not adjacent and (b < c or d < a)
            else:
                x, y = order[line(i, g)][h], order[line(i, h)][g]
                assert (a <= x <= b and c <= y <= d) == adjacent

    def section(i, j):
        # Even positions are nodes, odd positions are open gaps between nodes.
        boundary = set()
        hits = []
        required = set()
        for v, w, h, a, b in edges[i]:
            if j == h:
                required.update(range(2 * a, 2 * b + 1))
                boundary.update(range(2 * a, 2 * b + 1))
            else:
                t = order[line(i, h)][j]
                r = 2 * order[line(i, j)][h]
                if a <= t <= b:
                    boundary.add(r)
                if (side(v, j) > 0) != (side(w, j) > 0):
                    assert a <= t <= b
                    hits.append(r)
        assert len(hits) % 2 == 0
        covered = boundary | {x for x in range(11) if sum(r > x for r in hits) % 2}
        return covered, required

    pairs = Counter()
    for i, j in choose(range(8), 2):
        p, r = section(i, j)
        q, t = section(j, i)
        assert r == t and p & q == r
        pairs[sum(h == j for v, w, h, a, b in edges[i])] += 1
    assert pairs == {1: 20, 2: 8}
    return {"simple_faces": 8, "line_orders": len(order), "pairs": dict(pairs)}


def verify_strip(source, ref_set):
    # rv_strip.py uses (n,d), turning its last column into -d inside
    # bracket(). Reversing infinity flips all normal triples, and is
    # absorbed by reversing every finite row during normalization.
    raw = json.loads(source.read_text(encoding="utf-8"))["common_signs"]
    variants = []
    for mult in (1, -1):
        chars = "".join(
            ("+" if c == "-" else "-") if 8 in t and mult == -1 else c
            for t, c in zip(choose(range(9), 4), raw)
        )
        if normalize("rost-vigh", chars) in ref_set:
            variants.append((mult, reconstruct("rost-vigh", chars)))
    assert len(variants) == 2 and variants[0][1] == variants[1][1]
    return variants[0][1]


def main():
    report = {}
    for cert in json.loads((HERE / "certificates.json").read_text(encoding="utf-8")):
        key = cert["model"]
        tables = [row["signs"][:126] for row in cert["normalized_sign_tables"]]
        assert all(normalize(key, row) == row for row in tables)
        result = [reconstruct(key, row) for row in tables]
        if key == "rost-vigh" and "--strip" in sys.argv:
            details = verify_strip(HERE.parent / "rv-strip.json", set(tables))
            report["strip"] = {"both_infinity_conventions": True, **details}
        report[key] = result
    print(json.dumps(report, indent=2))
    (HERE / "arrangement.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
