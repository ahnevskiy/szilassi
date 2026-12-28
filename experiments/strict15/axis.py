"""Necessary conditions for a geometric fivefold axis in the strict K15 sample.

Run python -B experiments/strict15/axis.py, or pass the directory containing
audit.json and transport.json as the sole argument. Outputs a JSON report. All
sign tests and all angle-sector comparisons use integers. No embedding search.

WHY THE TEST COVERS EVERY FIVEFOLD REALIZATION

The combinatorial input supplies cyclic neighbor orders oriented coherently.
Choose the rotation through +72 degrees around a vertical axis. All four
nonidentity automorphisms are considered as its permutation. Their three
5-cycles are labelled A,B,C. An arbitrarily small *equivariant* perturbation
makes each plane a graph z=h_A+p_Ai.(x,y) with nonzero slopes p_Ai, distinct
h per orbit, distinct slope radii R_A and generic radii and phases for every
pair of orbits. This is possible because a representative plane for each
orbit varies freely. No face is horizontal (otherwise its orbit has one
plane). The trivalent vertices are transverse, so their locations vary
continuously. Simple faces persist. For two faces the part of their common
line strictly beyond each endpoint is locally missing from at least one of
them: otherwise both wedges would be reflex. This local condition persists;
away from the endpoints and the common segment, compactness preserves
disjointness. These are open conditions. Concurrence forced by the rotation
is allowed; no all-orbit triple occurs among the input vertices.

Consider one pair A,B. D(i,j,k) is the sign of the oriented area of their
three slopes. For i=A_0,j=A_d,k=B_t with d=1,2 its sign is that of

  R_A cos(d*pi/5) - R_B cos(phi_B - phi_A + (2t-d)*pi/5).

A cyclic relabelling or reversal gives all other signs involving these two
orbits. In each open sector of width pi/10 the cosines at the five possible
t have fixed order and sign, since all ties and zeros are sector boundaries.
For each d, exactly d exceed cos(d*pi/5). Hence negative D form a prefix
of the positive cosines sorted largest first. The prefix has length at
least d if R_B>R_A and at most d otherwise. We allow all these prefixes
independently. Drops in dimension such as exact sector boundaries may be
avoided by the small perturbation above.

The intersection line A_0 A_d projects to the line from 0 with direction
angle phi_A+d*pi/5. Its meeting point with B_t has signed radius with sign
sign(h_B-h_A)*D. Both ends of the edge have equal radial sign, as the
surface misses the whole axis: a point on it would lie on five faces.

DIRECTIONS, INTERSECTIONS AND LOCAL TURNS

Write V(i,j,k,l) for the sign of the determinant with rows (p,h)_s-(p,h)_i
for s=j,k,l. With h_B>h_A the AAAB and ABBB signs are those of the triple
on one orbit in cyclic order. For AABB the sign is minus the cross sign of
the two oriented chords, given by their two midpoint angles (val4).
For reversed height order every V changes sign. No V with four planes in
one orbit is used.

On i,j the signed value of plane l minus plane i at vertex ijk has sign
V(i,j,k,l)*D(i,j,k), by elimination of the horizontal coordinates. It
varies with slope of sign D(i,j,l) along J(p_j-p_i), where J rotates
counterclockwise through 90 degrees. Thus the sign delta_ij of the projected
edge from ijk to ijl in that direction is -V*D(i,j,k)*D(i,j,l). It agrees
with delta_ji since both traversal and J reverse. For each nonvertex
intersection of three planes, two of its three segments cannot both
contain that point internally. For this test use opposite signs of the
value of the third plane at the two ends. An unknown sign due to the
third orbit only weakens the test.

Let eta_i be the orientation of the projected polygon i (+ for CCW).
It is constant in each orbit. At a corner j -> k of this polygon, the
sign for a convex (+) vs reflex (-) corner is

  eta_i * delta_ij * delta_ik * D(i,j,k).

At the other two corners the formula permutes cyclically. The common D
must equal the majority sign of the three coefficients, since two reflex
wedges are forbidden. This forces D even for triples meeting all three
orbits. Join the three pairwise tables using the same edge directions,
radial signs, polygon orientations and consistent phase sectors. If AB,
AC, BC have odd sector midpoints m,n,o in units of pi/20, then m+o-n
is odd and has distance strictly less than 3 from 0 modulo 40.

Finally, the projected boundary of a simple polygon has turning number
eta_i. Join consecutive unit edge directions by the shorter arcs. A
generic line through their origin counts twice the winding: whenever
side changes, add the oriented sign of the turn. Use lines parallel to
J(p_(i+1)-p_i) and J(p_(i-1)-p_i) in the same orbit, perturbed so that
the sole edge on the line is on its positive side. Other sides only use
the distance-one D tables for the two pairs containing orbit i. For a
given polygon require a single choice working for both lines; choices
for different polygons may be independent, a relaxation.

An empty join after these necessary tests excludes geometric C5 only.
A surviving assignment would not certify an embedding.
"""

import json
import sys
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPECTED = "5e42fe5f21782efc8305cc225a7a0727c8941b815e8924c59f4076bba6b68244"


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def sign(x):
    need(x, "zero")
    return 1 if x > 0 else -1


def cycles(rot):
    out = []
    for i in range(15):
        if any(i in g for g in out):
            continue
        row = [i]
        while rot[row[-1]] != i:
            row.append(rot[row[-1]])
            need(len(row) <= 5, "permutation")
        need(len(row) == 5, "orbit")
        out.append(row)
    return out


def relabel(x, rot):
    orbs = cycles(rot)
    p = {v: 5 * j + i for j, g in enumerate(orbs) for i, v in enumerate(g)}
    rows = {
        p[int(k, 16)]: tuple(p[int(z, 16)] for z in v)
        for k, v in x["neighbors"].items()
    }
    return rows


def rotate(i, k):
    return 5 * (i // 5) + (i + k) % 5


def ends(rows, i, j):
    row = rows[i]
    p = row.index(j)
    return row[p - 1], row[(p + 1) % 14]


@lru_cache(None)
def edge(i, j):
    a, b = sorted([i, j], key=lambda t: t // 5)
    d = (b - a) % 5
    return (a // 5, b // 5, d if a // 5 != b // 5 else min(d, 5 - d))


def ordertri(a, b, c):
    return sign((c - a) % 5 - (b - a) % 5)


def cross(x):
    t = x % 40
    need(t % 20, "parallel")
    return 1 if t < 20 else -1


def absang(x):
    return min(x % 40, (-x) % 40)


def radii(sector, large):
    # measure angles in pi/20, open sectors length pi/10; all comparisons are integral
    arrs = []
    for m in [sector, -sector]:
        for d in [1, 2]:
            seq = sorted((absang(m + 8 * k - 4 * d), k) for k in range(5))
            lo, hi = (
                (d, sum(int(a < 10) for a, k in seq)) if (m > 0) == large else (0, d)
            )
            options = []
            for n in range(lo, hi + 1):
                signs = [1] * 5
                for a, k in seq[:n]:
                    signs[k] = -1
                options.append(tuple(signs))
            arrs.append(options)
    return product(*arrs)


@lru_cache(None)
def det3(i, j, k, S):
    a, b, c = i // 5, j // 5, k // 5
    if a == b == c:
        return ordertri(i, j, k)
    if a != b:
        i, j, k = (k, i, j) if c == a else (j, k, i)
    d = (j - i) % 5
    if d > 2:
        return -S[2 * (i // 5) + 4 - d][(k - j) % 5]
    return S[2 * (i // 5) + d - 1][(k - i) % 5]


@lru_cache(None)
def val4(i, j, k, l, m):
    L = [i, j, k, l]
    inv = sum(1 for u, v in combinations(L, 2) if u // 5 > v // 5)
    a, b, c, d = sorted(L, key=lambda t: t // 5)
    t = (-1) ** inv
    if c < 5:
        need(d >= 5, "same orbit")
        return t * ordertri(a, b, c)
    if b >= 5:
        need(a < 5, "same orbit")
        return t * ordertri(b, c, d)
    return -t * sign(b - a) * sign(d - c) * cross(m + 4 * (c + d - a - b))


def majority(i, j, k, d, e, eta):
    x, y, z = e[edge(i, j)], e[edge(j, k)], e[edge(k, i)]
    return d * (eta[i] * x * z + eta[j] * x * y + eta[k] * y * z) > 0


def assess(r):
    # Local labels 0..4, 5..9 belong to A and B, labels >=10 are placeholders.
    lines = [(0, 1), (0, 2), (5, 6), (5, 7)] + [(0, q) for q in range(5, 10)]
    end = {edge(i, j): ends(r, i, j) for i, j in lines}
    fixed = [e for e in end if max(end[e]) < 10]
    unknown = [e for e in end if e not in fixed]
    triples = [(i, j, k) for i, j in lines[:4] for k in ends(r, i, j) if k < 10]
    need(len(triples) == 4, "triple count")
    oriented = [
        (i, j, k) if ends(r, i, j)[1] == k else (i, k, j) for i, j, k in triples
    ]
    out = {}
    for m in range(1, 40, 2):
        for large in [False, True]:
            for S in radii(m, large):
                if any(
                    det3(i, j, k, S) != det3(i, j, l, S)
                    for i, j in lines[:4]
                    for k, l in [ends(r, i, j)]
                    if max(k, l) < 10
                ):
                    continue
                ds = {}
                for i, j in lines:
                    k, l = ends(r, i, j)
                    if max(k, l) >= 10:
                        continue
                    ds[edge(i, j)] = (
                        -val4(i, j, k, l, m) * det3(i, j, k, S) * det3(i, j, l, S)
                    )
                # ban a crossing on the three edges of a nonvertex triple
                bad = False
                for i, j in lines[:4]:
                    for k in range(5 * (1 - i // 5), 5 * (2 - i // 5)):
                        if k in ends(r, i, j):
                            continue
                        q = 0
                        for u, v, w in [(i, j, k), (j, k, i), (k, i, j)]:
                            x, y = ends(r, u, v)
                            if max(x, y) >= 10:
                                continue
                            if (
                                val4(u, v, x, w, m)
                                * val4(u, v, y, w, m)
                                * det3(u, v, x, S)
                                * det3(u, v, y, S)
                                < 0
                            ):
                                q += 1
                        if q > 1:
                            bad = True
                            break
                    if bad:
                        break
                if bad:
                    continue
                tchi = [(i, j, k, det3(i, j, k, S)) for i, j, k in oriented]
                for t in product((1, -1), repeat=len(unknown)):
                    e = ds | dict(zip(unknown, t))
                    for na, nb in product((1, -1), repeat=2):
                        eta = [na] * 5 + [nb] * 5

                        if any(not majority(*h, e, eta) for h in tchi):
                            continue
                        E = tuple(e[edge(i, j)] for i, j in lines)
                        radial = tuple(
                            det3(i, j, next(k for k in ends(r, i, j) if k < 10), S)
                            * (1 if i == 0 else -1)
                            if min(ends(r, i, j)) < 10
                            else 0
                            for i, j in lines[:4]
                        )
                        out.setdefault((na, nb, E, radial, m), set()).add(S)
    return out


@lru_cache(None)
def patched(rowa, rowb):
    return assess(
        {
            t: tuple(rotate(p, t % 5) for p in (rowa if t < 5 else rowb))
            for t in range(10)
        }
    )


def pair(rows, a, b):
    # cache only compressed two-orbit neighbor rows
    def f(i):
        return (0 if i // 5 == a else 5 if i // 5 == b else 10) + (
            i % 5 if i // 5 in (a, b) else 0
        )

    return patched(tuple(f(q) for q in rows[a * 5]), tuple(f(q) for q in rows[b * 5]))


def unpack(o, H):
    a, b, e, rr, m = o
    return (
        (a, *(x * H for x in e[0:2]), *(x * H for x in rr[:2])),
        (b, *(x * H for x in e[2:4]), *(x * H for x in rr[2:])),
        m,
        tuple(x * H for x in e[4:]),
    )


def combine(AB, AC, BC):
    # A and B pair data to agree on their shared directions and polar sides
    def allow(X, Y):
        return X[:3] == Y[:3] and all(
            x == 0 or y == 0 or x == y for x, y in zip(X[3:], Y[3:])
        )

    for hA, hB, hC in permutations(range(3)):
        L1 = [unpack(o, sign(hB - hA)) for o in AB]
        L2 = [unpack(o, sign(hC - hA)) for o in AC]
        L3 = [unpack(o, sign(hC - hB)) for o in BC]
        for (x, y, m, p), S1 in zip(L1, AB.values()):
            for (a, z, n, q), S2 in zip(L2, AC.values()):
                if not allow(x, a):
                    continue
                for (b, c, o, r), S3 in zip(L3, BC.values()):
                    if not allow(y, b) or not allow(z, c):
                        continue
                    if (m + o - n) % 40 not in (1, 39):
                        continue
                    yield (
                        (hA, hB, hC),
                        (x, y, z, a, b, c),
                        (m, n, o),
                        (p, q, r),
                        (S1, S2, S3),
                    )


def winding(rows, state):
    _, (X, Y, Z, _, _, _), _, runs, side = state
    outs = (X, Y, Z)
    pairidx = {(0, 1): 0, (0, 2): 1, (1, 2): 2}

    def d(i, j):
        a, b, v = edge(i, j)
        if a == b:
            return outs[a][v]
        return runs[pairidx[a, b]][v]

    def eta(i):
        return outs[i // 5][0]

    def T(i, j, k):
        return sign(
            eta(i) * d(i, j) * d(i, k)
            + eta(j) * d(i, j) * d(j, k)
            + eta(k) * d(i, k) * d(j, k)
        )

    def ref(i, j, S, alpha):
        if j == i + alpha:
            return 1
        if j // 5 == i // 5:
            return d(i, j) * ordertri(i, i + alpha, j)
        a, b = sorted((i // 5, j // 5))
        u, v = (0, 5) if i // 5 == a else (5, 0)
        return d(i, j) * det3(u, u + alpha, v + j % 5, S[pairidx[a, b]])

    for i in [0, 5, 10]:
        r = rows[i]
        terms = [
            (j, k, T(i, j, k) * d(i, j) * d(i, k)) for j, k in zip(r, r[1:] + r[:1])
        ]
        a = i // 5
        choices = []
        for pairname, group in zip(pairidx, side):
            if a not in pairname:
                choices.append([None])
            else:
                # The two reference directions use only the distance-one
                # signs for the current orbit, so identical prefixes coalesce.
                n = 2 * pairname.index(a)
                choices.append(list({item[n]: item for item in group}.values()))
        for S in product(*choices):
            for alpha in (1, 4):
                bits = {j: ref(i, j, S, alpha) for j in r}
                twice = sum(z for j, k, z in terms if bits[j] != bits[k])
                if twice != 2 * eta(i):
                    break
            else:
                break
        else:
            return i // 5
    return 3


def control(name):
    """Test signs, endpoint orders, majority and winding on exact known models."""
    model = json.loads(
        (HERE.parent / "surfaces" / "models" / (name + ".json")).read_text()
    )
    faces = model["faces"]
    verts = {k: tuple(map(Fraction, v)) for k, v in model["vertices"].items()}
    unit = {k: set(v) for k, v in faces.items()}
    row = {}
    for i, polygon in faces.items():
        row[i] = []
        for j, k in zip(polygon, polygon[1:] + polygon[:1]):
            (other,) = [l for l in faces if l != i and j in unit[l] and k in unit[l]]
            row[i].append(other)

    def sub(v, w):
        return tuple(a - b for a, b in zip(v, w))

    def xy(v, w):
        return v[0] * w[1] - v[1] * w[0]

    for a, b in product(range(1, 10), repeat=2):
        pts = {k: (x - a * z, y - b * z, z) for k, (x, y, z) in verts.items()}
        P, eta = {}, {}
        for i, polygon in faces.items():
            t = [pts[k] for k in polygon]
            denom = sum(xy(v, w) for v, w in zip(t, t[1:] + t[:1]))
            if not denom:
                break
            eta[i] = sign(denom)
            u, v = sub(t[1], t[0]), sub(t[2], t[0])
            p = (u[2] * v[1] - v[2] * u[1]) / xy(u, v)
            q = (v[2] * u[0] - u[2] * v[0]) / xy(u, v)
            h = t[0][2] - t[0][0] * p - t[0][1] * q
            need(all(z == h + p * x + q * y for x, y, z in t), "control plane")
            P[i] = (p, q, h)
        else:
            break
    else:
        raise ValueError("control viewing direction")

    def D(i, j, k):
        return sign(xy(sub(P[j], P[i]), sub(P[k], P[i])))

    def V(i, j, k, l):
        u, v, w = [sub(P[q], P[i]) for q in (j, k, l)]
        return sign(xy(u, v) * w[2] + xy(v, w) * u[2] + xy(w, u) * v[2])

    delta = {}
    for i, r in row.items():
        for h, j in enumerate(r):
            k, l = r[h - 1], r[(h + 1) % len(r)]
            u, v = faces[i][h], faces[i][(h + 1) % len(r)]
            direction = sign(xy(sub(P[j], P[i]), sub(pts[v], pts[u])))
            need(
                direction == -V(i, j, k, l) * D(i, j, k) * D(i, j, l),
                "control endpoint order",
            )
            delta[i, j] = direction
    corners = 0
    for i, r in row.items():
        side = {}
        for j in r:
            need(delta[i, j] == delta[j, i], "control opposite traversals")
            u, v = sub(P[j], P[i])[:2]
            side[j] = delta[i, j] * sign(u if u else v)
        twice = 0
        for j, k in zip(r, r[1:] + r[:1]):
            x, y, z = delta[i, j], delta[j, k], delta[k, i]
            need(
                D(i, j, k) == sign(eta[i] * x * z + eta[j] * x * y + eta[k] * y * z),
                "control reflex",
            )
            corners += 1
            if side[j] != side[k]:
                twice += D(i, j, k) * x * z
        need(twice == 2 * eta[i], "control winding")
    return {"corners": corners, "faces": len(row), "projection": [a, b]}


def run(audit, transport):
    need(
        audit["inputSha256LF"] == transport["catalogSHA256"] == EXPECTED,
        "input identity",
    )
    need(len(audit["maps"]) == len(transport["groups"]) == 16, "sample size")
    reports = []
    for n, (x, group) in enumerate(zip(audit["maps"], transport["groups"]), 1):
        need(n == group["scheme"] == x["id"], "sample order")
        aut = group["automorphisms"]
        need(
            len(aut) == len(set(map(tuple, aut))) == 5
            and tuple(aut[0]) == tuple(range(15)),
            "C5 required",
        )
        actions = []
        for rot in aut[1:]:
            rows = relabel(x, rot)
            for i, r in rows.items():
                need(set(r) == set(range(15)) - {i} and len(r) == 14, "neighbor order")
                for j, k in zip(r, r[1:] + r[:1]):
                    need(ends(rows, j, k)[1] == i, "incompatible traversals")
                    need(not (i // 5 == j // 5 == k // 5), "three in one orbit")
                    need(
                        ends(rows, rotate(i, 1), rotate(j, 1))[1] == rotate(k, 1),
                        "rotation action",
                    )
            data = [pair(rows, a, b) for a, b in combinations(range(3), 2)]
            count = Counter()
            for state in combine(*data):
                count[winding(rows, state)] += 1
            actions.append(
                {
                    "rotation": rot,
                    "orbits": cycles(rot),
                    "pairTableSizes": [len(w) for w in data],
                    "joined": sum(count.values()),
                    "failedAtOrbit": [count[j] for j in (0, 1, 2)],
                    "survivors": count[3],
                }
            )
        reports.append({"scheme": n, "actions": actions})
    return {
        "inputSha256LF": EXPECTED,
        "controls": {k: control(k) for k in ("tetrahedron", "szilassi")},
        "symmetry": "Euclidean rotation by 72 degrees",
        "maps": reports,
        "excluded": [
            r["scheme"]
            for r in reports
            if not any(a["survivors"] for a in r["actions"])
        ],
    }


if __name__ == "__main__":
    if len(sys.argv) == 2:
        base = Path(sys.argv[1])
        inp = [
            json.loads((base / (k + ".json")).read_text(encoding="utf-8-sig"))
            for k in ("audit", "transport")
        ]
    elif len(sys.argv) == 1:
        import audit
        import transport

        inp = [audit.run(), transport.run()]
    else:
        raise SystemExit("usage: axis.py [directory-with-audit-and-transport-json]")
    print(json.dumps(run(*inp), sort_keys=True, indent=2))
