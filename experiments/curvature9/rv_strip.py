"""Standard library. Certify the open strip of Röst–Vígh realizations in 09.6."""

import json
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

from experiments.evolution.concentration import PI_HI, PI_LO, angle, intersect
from experiments.surfaces.verify import MODELS, det, load, verify

D = Path(__file__).resolve().parent
assert __debug__


def rows(a, b, c, h):
    e = 3 * b / 4
    return [
        [a, -b, -1, 1],
        [-a, b, -1, 1],
        [a, b, 1, 1],
        [-a, -b, 1, 1],
        [c, -e, 1, -h],
        [-c, e, 1, -h],
        [c, e, -1, -h],
        [-c, -e, -1, -h],
    ]


def cot_bounds(k, s):
    lo, hi = Q(s), Q(s) + Q(1, 10**11)
    assert angle((1, 0, 0), (lo, 1, 0))[0] > k * PI_HI / 14
    assert angle((1, 0, 0), (hi, 1, 0))[1] < k * PI_LO / 14
    return lo, hi


def bracket(rows):
    return sum(
        (-1) ** i * r[3] * det(*(s[:3] for j, s in enumerate(rows) if j != i))
        for i, r in enumerate(rows)
    )


def sgn(x):
    assert x
    return "+" if x > 0 else "-"


def verify_strip():
    ref = load(MODELS / "rost-vigh.json")
    T = {
        v: [i for i, f in enumerate(ref["faces"].values()) if v in f]
        for v in ref["vertices"]
    }
    l, L = cot_bounds(1, "4.38128626753")
    m, M = cot_bounds(3, "1.25396033766")
    scale = [(x + 7 * y) / 6 for x, y in ((l, m), (L, M))]
    slope = [(7 * m - L) / 8, (7 * M - l) / 8]
    ulo, uhi = Q(1, 4), Q(251, 1000)
    hlo, hhi = Q(6, 25), Q(49, 200)
    assert ulo < slope[0] / scale[1] < slope[1] / scale[0] < uhi
    assert 0 < 4 * (1 - hhi) / L < 4 * (1 - hlo) / l < 1
    signed = []
    for u, h in product([ulo, uhi], [hlo, hhi]):
        P = rows(Q(1), Q(1), u, h)
        pts = {v: list(map(str, intersect(P, t))) for v, t in T.items()}
        V = verify(dict(vertices=pts, faces=ref["faces"]), mode="broad")
        assert V["genus"] == 3 and V["pairCounts"] == {"1": 20, "2": 8}
        for R, B in zip(P, V["planes"].values()):
            assert sum(v * w for v, w in zip(R[:3], B[:3])) > 0
        assert set(V["saddles"]) == set(map(str, range(5, 25)))
        signed.append(
            "".join(sgn(bracket(t)) for t in combinations(P + [[0, 0, 0, -1]], 4))
        )
    assert len(set(signed)) == 1 and len(signed[0]) == 126
    # All rows are affine in u only in the first column and in h only
    # in the last one: every determinant is multi-affine and has fixed sign.
    # Check the rotations reproducing the remaining vertices in each orbit.
    permutations = []
    for sx, sy in product([-1, 1], repeat=2):
        sz = sx * sy
        transformed = [[sx * x, sy * y, sz * z, h] for x, y, z, h in P]
        perm = [P.index(row) for row in transformed]
        vertex = {
            v: next(w for w in T if sorted(perm[i] for i in t) == T[w])
            for v, t in T.items()
        }
        for i, C in enumerate(ref["faces"].values()):
            f = list(ref["faces"].values())[perm[i]]
            assert {
                frozenset([vertex[x], vertex[y]]) for x, y in zip(C, C[1:] + C[:1])
            } == {frozenset([x, y]) for x, y in zip(f, f[1:] + f[:1])}
        permutations.append(vertex)
    for i in range(1, 25, 4):
        assert {int(perm[str(i)]) for perm in permutations} == set(range(i, i + 4))
    triples = [T[str(i)] for i in range(1, 25, 4)]
    assert triples == [[0, 1, 4], [0, 2, 5], [0, 3, 4], [0, 5, 6], [0, 5, 7], [0, 6, 7]]
    return dict(
        cot1=list(map(str, [l, L])),
        cot3=list(map(str, [m, M])),
        a=list(map(str, scale)),
        c=list(map(str, slope)),
        strip_u=list(map(str, [ulo, uhi])),
        strip_h=list(map(str, [hlo, hhi])),
        common_signs=signed[0],
        representatives=triples,
        rotations=permutations,
    )


if __name__ == "__main__":
    out = verify_strip()
    print(
        "All 126 signs constant. Six orbits, each of size 4. Domain and angle bounds verified."
    )
    (D / "rv-strip.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
