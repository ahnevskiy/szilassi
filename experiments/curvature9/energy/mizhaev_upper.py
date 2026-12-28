"""Independent integer/rational checks for the Mizhaev V2 upper family, 09.6.
Run through replay.py. No random seed.
"""

import json
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations as choose
from itertools import permutations
from math import ceil, floor
from pathlib import Path

from lower import lab, reference, sign

from experiments.evolution.concentration import (
    PI_HI,
    PI_LO,
    angle,
    atan_unit,
    intersect,
)
from experiments.surfaces.verify import (
    MODELS,
    dot,
    load,
    sub,
    verify,
)

ROOT = Path(__file__).parent
P = F(3, 4)


def tangent(t):
    """Enclose tan(pi*t) for 0<t<1/2 by interval bisection."""
    a, b = F(0), F(4)
    for count in range(44):
        m = (a + b) / 2
        if m > 1:
            lo, hi = atan_unit(1 / m)
            lo, hi = PI_LO / 2 - hi, PI_HI / 2 - lo
        else:
            lo, hi = atan_unit(m)
        if hi < t * PI_LO:
            a = m
        elif lo > t * PI_HI:
            b = m
        else:
            raise ArithmeticError("change an endpoint")
    assert a > 0 and b < 4
    return a, b


def constants():
    z = tangent(F(4, 11))
    v = tangent(F(15, 44))
    b = tangent(F(1, 44))
    q = (v[0] / (4 * z[1]), v[1] / (4 * z[0]))
    k = (1 / (1 + z[1] * b[1]), 1 / (1 + z[0] * b[0]))
    return z, q, k


def rows(p, q, r, s, h0, h6):
    return [
        (-p, q, 1, h0),
        (p, -q, 1, h0),
        (1, 0, 1, 1),
        (-1, 0, 1, 1),
        (0, 1, 1, -1),
        (0, -1, 1, -1),
        (r, s, 1, h6),
        (-r, -s, 1, h6),
    ]


def ref_rows():
    return rows(F(7, 10), F(1, 10), F(1, 10), F(7, 10), F(8, 13), -F(8, 13))


def reference_check(rows_ref):
    model = load(MODELS / "mizhaev.json")
    C, S, triples, reflex = reference("mizhaev")
    for num, t in enumerate(triples, 1):
        x, y, z = map(F, model["vertices"][str(num)])
        Y = (3 * x / 234, -3 * y / 234, z / 234)
        assert (
            tuple(i for i, row in enumerate(rows_ref) if dot(row[:3], Y) == row[3]) == t
        )


def parity(p):
    return (-1) ** sum(x > y for i, x in enumerate(p) for y in p[i + 1 :])


def determinant(R, t):
    n = len(t)
    return sum(
        parity(p) * prod(R[i][j] for i, j in zip(t, p)) for p in permutations(range(n))
    )


def prod(it):
    s = 1
    for v in it:
        s *= v
    return s


class Poly:
    """Sparse rational polynomial in epsilon, q, k."""

    def __init__(self, a):
        self.a = a if isinstance(a, dict) else {(0, 0, 0): F(a)}

    def __add__(self, x):
        if not isinstance(x, Poly):
            x = Poly(x)
        v = defaultdict(F, self.a)
        for t, y in x.a.items():
            v[t] += y
        return Poly({t: y for t, y in v.items() if y})

    __radd__ = __add__

    def __neg__(self):
        return self * (-1)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return x + (-self)

    def __mul__(self, x):
        if not isinstance(x, Poly):
            x = Poly(x)
        v = defaultdict(F)
        for t, y in self.a.items():
            for u, z in x.a.items():
                v[tuple(a + b for a, b in zip(t, u))] += y * z
        return Poly({t: y for t, y in v.items() if y})

    __rmul__ = __mul__


def uniform_signs():
    z, qa, ka = constants()
    rr = ref_rows()
    reference_check(rr)
    e, q, k = (Poly({t: F(1)}) for t in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
    A = rows(P, q, k * e * e, 1 - e, 1 - F(9, 4) * q, -1 + F(7, 5) * e)
    cases = {}
    for n in (3, 4):
        for t in choose(range(8), n):
            sigma = sign(determinant(rr, t))
            poly = Poly(0) + sigma * determinant(A, t)
            power = min(c[0] for c in poly.a)
            margin = sum(
                y
                * qa[int(y < 0)] ** j
                * ka[int(y < 0)] ** l
                * (F(1, 1000) ** (i - power) if y < 0 else int(i == power))
                for (i, j, l), y in poly.a.items()
            )
            assert sigma and margin > 0, (t, margin)
            cases[lab(t)] = dict(sign=sigma, power=power, margin=str(margin))
    assert len(cases) == 126
    print(
        "All 126 signs match on 0 < epsilon <= 1/1000. Lowest powers",
        dict(Counter(x["power"] for x in cases.values())),
    )
    return cases


def enclose(a, b):
    return [str(floor(a * 10**14)), str(ceil(b * 10**14))]


def sample(exponent):
    # Rational controls close to the analytic family, used for cross-checking only.
    z, q, k = (sum(v) / 2 for v in constants())
    e = F(1, 10**exponent)
    A = rows(P, q, k * e * e, 1 - e, 1 - F(9, 4) * q, -1 + F(7, 5) * e)
    B = [(a / e**2 + b / e, b * z, c, d) for a, b, c, d in A]
    _, _, T, r = reference("mizhaev")
    points = {str(i + 1): intersect(B, t) for i, t in enumerate(T)}
    model = dict(
        vertices={x: list(map(str, p)) for x, p in points.items()},
        faces=load(MODELS / "mizhaev.json")["faces"],
    )
    rep = verify(model, mode="broad", validation_only=True)
    assert rep["genus"] == 3
    K = [[2 * PI_LO, 2 * PI_HI] for i in T]
    for j, f in enumerate(model["faces"].values()):
        for i, v in enumerate(f):
            a, b = angle(
                sub(points[f[i - 1]], points[v]),
                sub(points[f[(i + 1) % len(f)]], points[v]),
            )
            if j in r[int(v) - 1]:
                a, b = 2 * PI_LO - b, 2 * PI_HI - a
            K[int(v) - 1][0] -= b
            K[int(v) - 1][1] -= a
    assert sum(x for x, y in K) <= -8 * PI_HI and sum(y for x, y in K) >= -8 * PI_LO
    xlo = sum((min(x * x, y * y) if x * y > 0 else 0) for x, y in K) / (2 * PI_HI) ** 2
    xhi = sum(max(x * x, y * y) for x, y in K) / (2 * PI_LO) ** 2
    print("rational control", exponent, "energy / (4*pi^2) x 10^14", enclose(xlo, xhi))
    return dict(
        exponent=exponent,
        energy_normalized=enclose(xlo, xhi),
        K_radians=[enclose(x, y) for x, y in K],
    )


LIMIT = [
    1,
    7,
    1,
    7,
    29,
    43,
    0,
    29,
    43,
    13,
    37,
    0,
    0,
    7,
    13,
    37,
    0,
    16,
    16,
    23,
    7,
    16,
    16,
    23,
]
if __name__ == "__main__":
    assert sum(F(x, 44) ** 2 for x in LIMIT) == F(61, 11)
    assert (
        sum(u if j in (5, 8, 20, 24) else -u for j, u in enumerate(LIMIT, 1)) == -4 * 44
    )
    data = dict(
        constants=[list(map(str, v)) for v in constants()],
        signs=uniform_signs(),
        limit=LIMIT,
        denominator=44,
        energy="61/11",
        rational_control_scale="1e-14",
        rational_controls=[sample(e) for e in (3, 5, 7)],
    )
    (ROOT / "mizhaev-upper.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf8", newline="\n"
    )
