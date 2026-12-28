"""Classify two specific signed arrangements. Standard library only.
Input faces are numbered in JSON order, starting at zero. Vertices start at 1.
The auxiliary row numbered 8 is (0,0,0,1).
"""

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations as choose
from itertools import product
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
TYPES = ("mizhaev", "rost-vigh")


def data(key, models=HERE):
    model = json.loads((models / (key + ".json")).read_text(encoding="utf-8-sig"))
    faces = [list(map(int, cycle)) for cycle in model["faces"].values()]
    xyz = {int(v): tuple(map(Fraction, p)) for v, p in model["vertices"].items()}
    assert list(sorted(xyz)) == list(range(1, 25))
    assert len(faces) == 8 and all(len(f) == len(set(f)) == 9 for f in faces)
    tri = {v: tuple(i for i, f in enumerate(faces) if v in f) for v in range(1, 25)}
    assert len(set(tri.values())) == 24 and all(len(t) == 3 for t in tri.values())
    edges = Counter(
        tuple(sorted((u, v))) for f in faces for u, v in zip(f, f[1:] + f[:1])
    )
    assert len(edges) == 36 and set(edges.values()) == {2}
    assert all(len(set(tri[u]) & set(tri[v])) == 2 for u, v in edges)
    return faces, tri, xyz


def formula(key):
    faces, tri, _ = data(key)
    brackets = {q: i for i, q in enumerate(choose(range(9), 4), 1)}
    sides = {
        vf: i
        for i, vf in enumerate(
            ((v, f) for v in tri for f in range(8) if f not in tri[v]), 127
        )
    }
    turns = {vf: i for i, vf in enumerate(((v, f) for v in tri for f in tri[v]), 247)}
    assert (len(brackets), len(sides), len(turns)) == (126, 120, 72)

    def B(*q):
        return (-1) ** sum(a > b for a, b in choose(q, 2)) * brackets[tuple(sorted(q))]

    cnf = []

    def positive_product(*row):
        # Forbid exactly the assignments where the given literals have product -1.
        for signs in product([-1, 1], repeat=len(row)):
            if prod(signs) == -1:
                cnf.append([-s * x for s, x in zip(signs, row)])

    for i in range(8):
        v = next(v for v in tri if i not in tri[v])
        cnf.append([sides[v, i]])
    cnf.append([B(*tri[1], 8)])
    for (v, f), s in sides.items():
        positive_product(s, B(*tri[v], f), B(*tri[v], 8))
    for v, t in tri.items():
        for f, g in choose(t, 2):
            cnf.append([turns[v, f], turns[v, g]])
    counts = Counter()
    for f, cycle in enumerate(faces):
        lines = []
        for j, u in enumerate(cycle):
            v = cycle[(j + 1) % 9]
            (g,) = (set(tri[u]) & set(tri[v])) - {f}
            lines.append((u, v, g))
            a, b = cycle[j - 1], cycle[(j + 2) % 9]
            positive_product(turns[u, f], turns[v, f], sides[a, g], sides[b, g])
            counts["adjacent"] += 1
            for z in cycle:
                if z not in (u, v) and g in tri[z]:
                    (h,) = set(tri[z]) - {f, g}
                    positive_product(sides[u, h], sides[v, h])
                    counts["on-line"] += 1
        for (u, v, g), (a, b, h) in choose(lines, 2):
            if len({u, v, a, b}) < 4:
                continue
            if (
                (u, h) not in sides
                or (v, h) not in sides
                or (a, g) not in sides
                or (b, g) not in sides
            ):
                continue
            counts["crossing"] += 1
            for x, y in product([-1, 1], repeat=2):
                cnf.append(
                    [
                        x * sides[u, h],
                        -x * sides[v, h],
                        y * sides[a, g],
                        -y * sides[b, g],
                    ]
                )
    # Grassmann-Pluecker relation on the 9 rows. The three terms, with
    # their explicit signs, cannot all be positive or all be negative.
    for i, j in choose(range(9), 2):
        for a, b, c, d in choose([k for k in range(9) if k not in (i, j)], 4):
            counts["GP"] += 1
            pairs = [
                (B(i, j, a, b), B(i, j, c, d)),
                (-B(i, j, a, c), B(i, j, b, d)),
                (B(i, j, a, d), B(i, j, b, c)),
            ]
            for common in [-1, 1]:
                for xs in product([-1, 1], repeat=3):
                    cnf.append(
                        [
                            z
                            for (x, y), s in zip(pairs, xs)
                            for z in (-s * x, -common * s * y)
                        ]
                    )
    assert counts["GP"] == 1260
    assert {abs(x) for c in cnf for x in c} == set(range(1, 319))
    return cnf, brackets, sides, turns, counts


def det(rows):
    if not rows:
        return 1
    return sum(
        (-1) ** i * x * det([r[:i] + r[i + 1 :] for r in rows[1:]])
        for i, x in enumerate(rows[0])
    )


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return tuple(a[i - 2] * b[i - 1] - a[i - 1] * b[i - 2] for i in range(3))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sign(x):
    assert x
    return 1 if x > 0 else -1


def assignments(key, brackets, sides, turns):
    faces, tri, xyz = data(key)
    by_tri = {t: v for v, t in tri.items()}
    perms = [tuple(range(8))]
    if key == "rost-vigh":
        perms.append((4, 7, 6, 5, 2, 1, 0, 3))
    for perm in perms:
        # Relabel the same exact control. Validate the map on every face cycle.
        pi = {v: by_tri[tuple(sorted(perm[i] for i in t))] for v, t in tri.items()}
        for i, face in enumerate(faces):
            seq = [pi[v] for v in face]
            old = faces[perm[i]]
            assert any(
                row[j:] + row[:j] == seq for row in (old, old[::-1]) for j in range(9)
            )
        pt = {pi[v]: x for v, x in xyz.items()}
        val = {}
        planes = []
        reflex = []
        for i, face in enumerate(faces):
            poly = [pt[v] for v in face]
            area = tuple(
                map(sum, zip(*(cross(a, b) for a, b in zip(poly, poly[1:] + poly[:1]))))
            )
            d = dot(poly[0], area)
            assert all(dot(p, area) == d for p in poly)
            first = next(v for v in tri if i not in tri[v])
            factor = sign(dot(pt[first], area) - d)
            planes.append(tuple(factor * x for x in area + (-d,)))
            for v in tri:
                if i not in tri[v]:
                    val[sides[v, i]] = factor * sign(dot(pt[v], area) - d)
            reflex.append([])
            for j, v in enumerate(face):
                s = sign(
                    dot(
                        area,
                        cross(
                            minus(poly[j], poly[j - 1]),
                            minus(poly[(j + 1) % 9], poly[j]),
                        ),
                    )
                )
                val[turns[v, i]] = s
                if s < 0:
                    reflex[-1].append(v)
        planes.append((0, 0, 0, 1))
        orientation = sign(det([planes[h] for h in (*tri[1], 8)]))
        for t, k in brackets.items():
            val[k] = orientation * sign(det([planes[h] for h in t]))
        assert sorted(val) == list(range(1, 319))
        pos = [v for v in tri if all(val[turns[v, i]] == 1 for i in tri[v])]
        assert len(pos) == 4 and sum(map(len, reflex)) == 20
        assert det([pt[v] + (1,) for v in pos])
        yield (
            [k * val[k] for k in sorted(val)],
            dict(permutation=perm, positive=pos, reflex=reflex),
        )


def blocked(key):
    cnf, brackets, sides, turns, counts = formula(key)
    exclusions = []
    results = []
    for solution, desc in assignments(key, brackets, sides, turns):
        truth = set(solution)
        assert all(any(lit in truth for lit in c) for c in cnf)
        exclusions.append([-x for x in solution])
        results.append(
            desc | {"signs": "".join("+" if x > 0 else "-" for x in solution)}
        )
    assert len(set(tuple(c) for c in exclusions)) == len(exclusions)
    return cnf + exclusions, results, dict(counts)


if __name__ == "__main__":
    for key in TYPES:
        cnf, rows, counts = blocked(key)
        print(key, len(cnf), counts, [row["positive"] for row in rows])
