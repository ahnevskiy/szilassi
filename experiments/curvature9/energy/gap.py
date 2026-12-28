"""Exact quantitative gap above 65/12 for Mizhaev V2. See note 54.
Only Sympy rational linear algebra, integer operations and fractions are used.
"""

import json
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations as choose
from itertools import product
from math import factorial, isqrt
from pathlib import Path

import sympy as sp
from lower import DATA, T, lab, reference

from experiments.evolution.concentration import PI_HI, PI_LO

DELTA = F(1, 50)
WEIGHTS = (F(1), F(1, 10), F(13, 100), -F(9, 50))
PERM = (7, 6, 4, 5, 3, 2, 0, 1)
MODEL = "mizhaev"
C, _, TR, _ = reference(MODEL)
den, g, w, aux = DATA[MODEL]
AUX = [tuple(map(int, t)) for t in aux]


def parity(t):
    return (-1) ** sum(x > y for i, x in enumerate(t) for y in t[i + 1 :])


def indices(t):
    return tuple(sorted(t))


def orbit(t, s):
    for j in range(s):
        t = tuple(PERM[i] for i in t)
    return t


def verify_permutations():
    for s in range(4):
        assert (
            len({parity(orbit(t, s)) * C[indices(orbit(t, s))] * C[t] for t in T}) == 1
        )
        assert {indices(orbit(t, s)) for t in AUX} == set(AUX)
        assert all(g[TR.index(indices(orbit(t, s)))] == g[j] for j, t in enumerate(TR))


def solve_affine():
    a, b = [], []
    for q in choose(range(8), 4):
        ts = [q[:j] + q[j + 1 :] for j in range(4)]
        signs = [C[t] * (-1) ** j for j, t in enumerate(ts)]
        a.append([signs[ts.index(t)] if t in ts else 0 for t in T])
        b.append(2 * signs[0] if len(set(signs)) == 1 else 0)
    A = sp.Matrix(a)
    U = sp.Matrix([[int(t == j) for j in T] for t in TR])
    W = sp.Matrix([[int(t == j) for j in T] for t in AUX])
    # a* is determined by the four-normal identities, together with U a*=g/d.
    v = sp.linsolve((A.col_join(U), sp.Matrix(b).col_join(sp.Matrix(g) / den)))
    v = sp.Matrix(list(v)[0])
    assert not v.free_symbols and W * v == sp.zeros(4, 1)
    assert all(den * x == int(den * x) for x in v)
    Z = sp.Matrix.hstack(*A.nullspace())
    Z1 = sp.Matrix.hstack(*A.col_join(W).nullspace())
    assert Z.shape == (56, 21) and Z1.shape == (56, 17)
    D = U * Z1
    B = Z1 * (D.T * D).inv() * D.T
    R = W * Z
    H = (Z - B * U * Z) * R.T * (R * R.T).inv()
    assert (B * U + H * W) * Z == Z

    def row(t):
        j = T.index(t)
        return int(den * v[j]), tuple(map(F, B.row(j))), tuple(map(F, H.row(j)))

    return {t: row(t) for t in T}


# Outward-rounded bounds. A polynomial of degree 23 at x=pi_lo*t/24 suffices.
N = 10**9


@lru_cache(None)
def trig(t):
    assert abs(t) <= 24
    x = t * PI_LO / 24
    R = PI_HI**24 / factorial(24) + (PI_HI - PI_LO)

    def series(j):
        a = sum((-1) ** (i // 2) * x**i / factorial(i) for i in range(j, 24, 2))
        m = F(round(a * N), N)
        assert abs(a - m) + R <= F(1, N)
        return m

    return series(1), series(0)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def upper_sqrt(x):
    assert x >= 0
    return F(1 + isqrt(x.numerator * N * N // x.denominator), N)


def vmax(u, v):
    # max u*r + 4/5 v*(delta-r^2) for 0<=r<=sqrt(delta), u,v>=0
    if v and (5 * u) ** 2 <= (8 * v) ** 2 * DELTA:
        return F(5, 16) * u * u / v + F(4, 5) * v * DELTA
    return u * upper_sqrt(DELTA)


def orientation_data(V, t):
    j = indices(t)
    h = parity(t) * C[j]
    y, b, a = V[j]
    s, c = trig(h * y)
    return s, c, tuple(h * x for x in b), tuple(h * x for x in a)


def terms(V, s, col):
    a, b, c, d = (3, 5, 6, 7)
    for i, mu in zip((0, 1, 2, 4), WEIGHTS):
        t, u = [((i, a, b), (i, c, d)), ((i, a, c), (i, d, b)), ((i, a, d), (i, b, c))][
            col
        ]
        yield mu, orientation_data(V, orbit(t, s)), orientation_data(V, orbit(u, s))


def cell(V, s, col):
    val = F(0)
    dx = [F(0)] * 24
    ds = [F(0)] * 4
    dxerr = [F(0)] * 24
    dserr = [F(0)] * 4
    L = sp.zeros(24, 24)
    G = sp.zeros(4, 4)
    for mu, (su, cu, Bu, Hu), (sv, cv, Bv, Hv) in terms(V, s, col):
        # The two trigonometric factors differ from their exact values by <=1/N.
        assert max(abs(su), abs(cu), abs(sv), abs(cv)) <= 1
        val += mu * su * sv - abs(mu) * F(2, N)
        for t, err, p, q in ((dx, dxerr, Bu, Bv), (ds, dserr, Hu, Hv)):
            for j, (x, y) in enumerate(zip(p, q)):
                t[j] += mu * PI_LO * (cu * sv * x + cv * su * y)
                err[j] += (
                    abs(mu) * (PI_HI * F(2, N) + (PI_HI - PI_LO)) * (abs(x) + abs(y))
                )
        M = sp.Matrix([Bu, Bv])
        L += abs(mu) * (M.T * M)
        M = sp.Matrix([Hu, Hv])
        G += abs(mu) * (M.T * M)
    assert L.trace() > 0 and G.trace() > 0
    return val, dx, ds, dxerr, dserr, L, G


def spectrum(A):
    # For nonnegative eigenvalues, lambda_max^16 <= trace(A^16).
    # Thus sqrt(lambda_max) <= trace(A^16)^(1/32).
    D = sp.ilcm(*(x.q for x in A))
    L = (D * A).applyfunc(int)
    for j in range(4):
        L = L * L
    trace = int(L.trace())
    n = int(D) ** 16
    k = int(sp.integer_nthroot(trace * N**32 // n, 32)[0]) + 1
    assert k**32 * n > trace * N**32
    return F(k, N)


def check_choice(cells, branch):
    items = [cells[j, a] for j, a in enumerate(branch)]

    def avg(j, n):
        return [sum(a[j][i] for a in items) / 4 for i in range(n)]

    val = sum(a[0] for a in items) / 4
    u = upper_sqrt(sum((abs(x) + e) ** 2 for x, e in zip(avg(1, 24), avg(3, 24))))
    v = max([F(0)] + [-x + e for x, e in zip(avg(2, 4), avg(4, 4))])
    first = vmax(u, v)
    L = sum((a[5] for a in items), sp.zeros(24, 24)) / 4
    G = sum((a[6] for a in items), sp.zeros(4, 4)) / 4
    l = spectrum(L)
    h = upper_sqrt(F(max(G.diagonal())))
    second = PI_HI**2 / 2 * vmax(l, h) ** 2
    margin = val - first - second
    assert margin > 0, (branch, float(val), float(first), float(second), float(margin))
    return dict(
        value_lo=str(val),
        u=str(u),
        v=str(v),
        linear_hi=str(first),
        ell=str(l),
        h=str(h),
        quadratic_hi=str(second),
        margin_lo=str(margin),
    )


def main():
    verify_permutations()
    V = solve_affine()
    cells = {(s, c): cell(V, s, c) for s in range(4) for c in range(3)}
    checks = {}
    for branch in product(range(3), repeat=4):
        # Cyclic rotations give the same four-term average after relabelling.
        # Check all branches explicitly for transparency.
        checks[lab(branch)] = check_choice(cells, branch)
    worst = min(checks, key=lambda t: F(checks[t]["margin_lo"]))
    m = F(checks[worst]["margin_lo"])
    assert m > F(1, 1000)
    print(
        "All",
        len(checks),
        "assignments passed. Worst assignment",
        worst,
        "margin >",
        int(m * 10**6),
        "/ 1000000",
    )
    print(
        "Mizhaev V2: lower",
        F(65, 12) + DELTA,
        "Rost-Vigh: target",
        F(38, 7),
        "separation at least",
        F(65, 12) + DELTA - F(38, 7),
    )
    data = dict(
        delta=str(DELTA),
        weights=list(map(str, WEIGHTS)),
        permutation=PERM,
        target_areas={lab(t): V[t][0] for t in T},
        target_denominator=24,
        checks=checks,
    )
    (Path(__file__).parent / "gap.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf8", newline="\n"
    )


if __name__ == "__main__":
    main()
