"""Independent high-precision polar angles and exact check of the signed tables."""

import itertools
import json
import math
from fractions import Fraction as Q
from pathlib import Path

from mpmath import mp

mp.dps = 80
d = Path(__file__).resolve().parent


def read(n):
    return json.loads((d / n).read_text("utf8"))


def cv(z):
    p = Q(z)
    return mp.mpf(p.numerator) / p.denominator


def sub(x, y):
    return [s - t for s, t in zip(x, y)]


def cross(u, v):
    u, v = u[:3], v[:3]
    return [u[i - 2] * v[i - 1] - v[i - 2] * u[i - 1] for i in range(3)]


def dot(u, v):
    return sum(s * t for s, t in zip(u, v))


def sign(x):
    assert x
    return 1 if x > 0 else -1


def check(row, cert):
    pos = set(row["positive"])
    assert pos == set(row["hull"]) and len(pos) == 4
    vertices = row["vertices"]
    scale = math.lcm(*(Q(x).denominator for v in vertices.values() for x in v))
    P = {v: [int(Q(x) * scale) for x in p] for v, p in vertices.items()}
    for a, b, c in itertools.combinations(pos, 3):
        n = cross(sub(P[a], P[b]), sub(P[c], P[b]))
        assert (
            len({sign(dot(sub(P[v], P[b]), n)) for v in P if v not in (a, b, c)}) == 1
        )
    support = set()
    U = []
    T = {v: [] for v in P}
    for face, C in row["faces"].items():
        h = pos.intersection(C)
        assert len(h) in (1, 2)
        edges = list(zip(C, C[1:] + C[:1]))
        if len(h) == 2:
            assert any({i, j} == h for i, j in edges)
            support.add(tuple(sorted(h)))
        n = tuple(map(sum, zip(*(cross(P[i], P[j]) for i, j in edges))))
        for i in C:
            T[i].append(len(U))
        U.append(n)
    assert len(support) == 2 and len(set().union(*support)) == 4
    N = [[x / mp.sqrt(dot(n, n)) for x in n] for n in U]
    polar = {}
    for v, (i, j, k) in T.items():
        a, b, c = N[i], N[j], N[k]
        area = 2 * mp.atan2(
            abs(dot(a, cross(b, c))), 1 + dot(a, b) + dot(a, c) + dot(b, c)
        )
        z = area if v in pos else -area
        lo, hi = map(cv, row["K"][v])
        assert lo <= z <= hi
        polar[v] = z
    assert abs(sum(polar.values()) + 8 * mp.pi) < mp.mpf("1e-56")
    E = sum(x * x for x in polar.values())
    assert cv(row["energy"][0]) <= E <= cv(row["energy"][1])
    order = [[] for i in range(8)]
    labels = row["labels"]
    for v, F in T.items():
        for f in F:
            order[f].append(int(labels[v]))
    controls = read("combinatorics/" + row["type"] + ".json")
    unique = [set(map(int, f)) for f in controls["faces"].values()]
    reorder = [list(map(set, order)).index(s) for s in unique]
    U = [U[i] for i in reorder]
    faces = [list(map(int, f)) for f in controls["faces"].values()]
    p = {int(labels[i]): pt for i, pt in P.items()}
    sides = []
    planes = []
    for f, C in enumerate(faces):
        n = U[f]
        rhs = dot(n, p[C[0]])
        col = {v: dot(n, p[v]) - rhs for v in range(1, 25) if v not in C}
        s = sign(next(iter(col.values())))
        planes.append([s * j for j in (*n, -rhs)])
        sides.append({i: sign(val) * s for i, val in col.items()})
    planes.append([0, 0, 0, 1])

    def bracket(B):
        a, b, c, e = B
        return (
            dot(cross(a, b), c) * e[3]
            - dot(cross(a, b), e) * c[3]
            + dot(cross(a, c), e) * b[3]
            - dot(cross(b, c), e) * a[3]
        )

    D = sign(bracket([planes[j] for j, f in enumerate(faces) if 1 in f] + [planes[8]]))
    polarity = [D * sign(bracket(B)) for B in itertools.combinations(planes, 4)]
    polarity.extend(
        sides[i][v] for v in range(1, 25) for i in range(8) if v in sides[i]
    )
    for v in range(1, 25):
        for i, f in enumerate(faces):
            if v not in f:
                continue
            u, w = p[f[f.index(v) - 1]], p[f[(f.index(v) + 1) % 9]]
            orient = [
                sum(t)
                for t in zip(*(cross(p[j], p[k]) for j, k in zip(f, f[1:] + f[:1])))
            ]
            polarity.append(sign(dot(orient, cross(sub(p[v], u), sub(w, p[v])))))
    key = "".join("+" if x > 0 else "-" for x in polarity)
    assert len(key) == 318
    index = [s["signs"] for s in cert[row["type"]]].index(key)
    return index + 1


if __name__ == "__main__":
    cert = {
        x["model"]: x["normalized_sign_tables"]
        for x in read("combinatorics/certificates.json")
    }
    rows = read("measures.json") + [z["result"] for z in read("symmetric.json")]
    indices = [check(t, cert) for t in rows]
    print(
        "Independent polar angles, contacts and all 318 signs checked on",
        len(rows),
        "models,",
        len(rows) * 24,
        "vertices.",
    )
    print("Second RV labelling on", sum(k == 2 for k in indices), "cases.")
