"""Independent verification of gap.json, standard Python only.

Reconstruct the affine chart using the triangles through 0 and a KKT system.
Use repeated half-angles and rational interval arithmetic instead of Taylor.
Use Sylvester's criterion instead of traces for the spectral estimates.
"""

import json
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations as choose
from itertools import permutations, product
from math import isqrt, lcm

from audit_lower import CLAIMS, HERE, lab, oriented, sign, triple

if not __debug__:
    raise RuntimeError("Assertions required")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b) if x and y)


def trans(M):
    return list(zip(*M))


def mm(A, B):
    cols = trans(B)
    return [[dot(a, b) for b in cols] for a in A]


def solve(A, B):
    n = len(A)
    M = [list(map(Q, a + b)) for a, b in zip(A, B)]
    for i in range(n):
        j = next(j for j in range(i, n) if M[j][i])
        M[i], M[j] = M[j], M[i]
        pivot = M[i][i]
        M[i] = [x / pivot for x in M[i]]
        for k, r in enumerate(M):
            if k != i and r[i]:
                M[k] = [x - r[i] * y for x, y in zip(r, M[i])]
    return [r[n:] for r in M]


key = "mizhaev"
sites, N = oriented(key)
d, w, g, extra, L = CLAIMS[key]
delta = Q(1, 50)
labels = list(choose(range(8), 3))
C = {t: sign(triple(*(N[i] for i in t))) for t in permutations(range(8), 3)}
p = (7, 6, 4, 5, 3, 2, 0, 1)
weights = (Q(1), Q(1, 10), Q(13, 100), -Q(9, 50))


def affine(cert):
    y = {t: cert["target_areas"][lab(t)] for t in labels}
    assert d == cert["target_denominator"] == 24
    assert tuple(y[t] for t in sites.values()) == g
    assert all(y[tuple(map(int, t))] == 0 for t in extra)
    # Differences are parametrized by the 21 entries indexed by (0,i,j).
    base = [t for t in labels if t[0] == 0]
    Z = {}
    for t in labels:
        if t[0] == 0:
            Z[t] = [int(t == u) for u in base]
        else:
            i, j, k = t
            Z[t] = [
                C[t] * C[u] * ((u == (0, j, k)) - (u == (0, i, k)) + (u == (0, i, j)))
                for u in base
            ]
    for q in choose(range(8), 4):
        ts = [q[:r] + q[r + 1 :] for r in range(4)]
        b = [(-1) ** r * C[t] for r, t in enumerate(ts)]
        assert dot(b, [y[t] for t in ts]) == (2 * d * b[0] if abs(sum(b)) == 4 else 0)
        assert not any(dot(b, col) for col in trans([Z[t] for t in ts]))
    X = [Z[t] for t in sites.values()]
    W = [Z[tuple(map(int, t))] for t in extra]
    # Minimize ||X z - x||^2 subject to W z = s. For actual differences
    # the exact solution has zero residual and zero Lagrange multipliers.
    K = [a + list(b) for a, b in zip(mm(trans(X), X), trans(W))] + [
        r + [0] * 4 for r in W
    ]
    rhs = [list(row) + [0] * 4 for row in trans(X)] + [
        [int(j == 24 + i) for j in range(28)] for i in range(4)
    ]
    P = solve(K, rhs)[:21]
    assert mm(P, X + W) == [[int(i == j) for j in range(21)] for i in range(21)]
    chart = mm([Z[t] for t in labels], P)
    return {t: (y[t], row) for t, row in zip(labels, chart)}


def pi():
    # pi/4 = atan(1/2)+atan(1/3).
    def arctan(q, n):
        return sum(Q((-1) ** k, q ** (2 * k + 1) * (2 * k + 1)) for k in range(n))

    low = 4 * sum(arctan(q, 40) for q in (2, 3))
    high = 4 * sum(arctan(q, 41) for q in (2, 3))
    scale = 10**20
    return Q(low * scale // 1, scale), Q(high * scale // 1 + 1, scale)


pi_low, pi_high = pi()
assert 3 < pi_low < pi_high < Q(22, 7)
S = 10**18


def sqrt_interval(a):
    x, y = a
    assert 0 <= x <= y
    return Q(isqrt(int(x * S * S)), S), Q(isqrt(int(y * S * S)) + 1, S)


def times(a, b):
    v = [x * y for x in a for y in b]
    return Q(min(v) * S // 1, S), Q(max(v) * S // 1 + 1, S)


def plus(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[1], -a[0]


def const(x):
    return x, x


def scale(a, x):
    return (a[0] * x, a[1] * x) if x >= 0 else (a[1] * x, a[0] * x)


def halfangle(c):
    return sqrt_interval(scale(plus(const(1), neg(c)), Q(1, 2))), sqrt_interval(
        scale(plus(const(1), c), Q(1, 2))
    )


sine, cosine = const(0), const(Q(1, 2))
for _ in range(3):
    sine, cosine = halfangle(cosine)  # pi/3 -> pi/24


@lru_cache(None)
def trig(t):
    assert -24 <= t <= 24
    if t < 0:
        s, c = trig(-t)
        return neg(s), c
    if not t:
        return const(Q(0)), const(Q(1))
    s, c = trig(t - 1)
    return plus(times(c, sine), times(s, cosine)), plus(
        times(c, cosine), neg(times(s, sine))
    )


def cell(chart, r, col):
    def get(t):
        for _ in range(r):
            t = tuple(p[i] for i in t)
        v, row = chart[tuple(sorted(t))]
        h = C[t]
        return trig(h * v), [h * v for v in row]

    a, b, c, d = 3, 5, 6, 7
    pairing = [((a, b), (c, d)), ((a, c), (d, b)), ((a, d), (b, c))][col]
    val = Q(0)
    grad = [const(Q(0)) for _ in range(28)]
    gram = [[Q(0)] * 28 for _ in range(28)]
    for i, mu in zip((0, 1, 2, 4), weights):
        (s, c), z = get((i, *pairing[0]))
        (t, e), u = get((i, *pairing[1]))
        amp = mu / 4
        val += scale(times(s, t), amp)[0]
        f = scale(times((pi_low, pi_high), times(c, t)), amp)
        g = scale(times((pi_low, pi_high), times(e, s)), amp)
        for j in range(28):
            grad[j] = plus(grad[j], plus(scale(f, z[j]), scale(g, u[j])))
            if not (z[j] or u[j]):
                continue
            for k in range(j, 28):
                if z[k] or u[k]:
                    gram[j][k] += abs(amp) * (z[j] * z[k] + u[j] * u[k])
    return val, grad, gram


def pd(M):
    # Positive leading principal minors by fraction-free elimination.
    den = lcm(*(x.denominator for row in M for x in row))
    a = [[int(x * den) for x in row] for row in M]
    n = len(a)
    last = 1
    for i in range(n):
        pivot = a[i][i]
        assert pivot > 0
        for j in range(i + 1, n):
            for k in range(j, n):
                num = a[j][k] * pivot - a[i][k] * a[i][j]
                a[j][k], rem = divmod(num, last)
                assert rem == 0
        last = pivot


def max_squared(u, v):
    # Critical point of r -> ur+4v(delta-r^2)/5 tested without square roots.
    assert u >= 0 and v >= 0
    if v and 25 * u * u < 64 * v * v * delta:
        r = 5 * u / (8 * v)
        return (u * r + 4 * v * (delta - r * r) / 5) ** 2
    return u * u * delta


def check(rows, saved):
    val = sum(row[0] for row in rows)
    b = {k: Q(x) for k, x in saved.items()}
    assert val >= b["value_lo"]
    gradient = [
        (sum(r[1][j][0] for r in rows), sum(r[1][j][1] for r in rows))
        for j in range(28)
    ]
    assert sum(max(x * x, y * y) for x, y in gradient[:24]) <= b["u"] ** 2
    assert max([Q(0)] + [-x for x, y in gradient[24:]]) <= b["v"]
    gram = [[sum(r[2][j][k] for r in rows) for k in range(28)] for j in range(28)]
    assert all(gram[j][j] <= b["h"] ** 2 for j in range(24, 28))
    pd(
        [
            [(b["ell"] ** 2 if j == k else Q(0)) - gram[j][k] for k in range(24)]
            for j in range(24)
        ]
    )
    assert b["linear_hi"] >= 0 and b["linear_hi"] ** 2 >= max_squared(b["u"], b["v"])
    assert b["quadratic_hi"] >= pi_high**2 * max_squared(b["ell"], b["h"]) / 2
    assert (
        b["value_lo"] - b["linear_hi"] - b["quadratic_hi"]
        >= b["margin_lo"]
        > Q(4893, 10**6)
    )
    return b["margin_lo"]


def main():
    source = HERE.parent / "energy" / "gap.json"
    cert = json.loads(source.read_text(encoding="utf-8"))
    assert (
        tuple(map(Q, cert["weights"])) == weights
        and tuple(cert["permutation"]) == p
        and Q(cert["delta"]) == delta
    )
    chart = affine(cert)
    cells = {(j, c): cell(chart, j, c) for j in range(4) for c in range(3)}
    counts = {}
    for branch in product(range(3), repeat=4):
        counts[lab(branch)] = check(
            [cells[i, c] for i, c in enumerate(branch)], cert["checks"][lab(branch)]
        )
    worst = min(counts, key=counts.get)
    assert len(counts) == 81 and worst == "2222"
    assert L + delta == Q(1631, 300) and L + delta - Q(38, 7) == Q(17, 2100)
    result = {
        "tested": len(counts),
        "worst": worst,
        "strict_margin_over": "4893/1000000",
        "gap": str(delta),
        "strict_lower": str(L + delta),
        "strict_separation": str(L + delta - Q(38, 7)),
        "source_sha256": sha256(source.read_bytes()).hexdigest(),
    }
    print(json.dumps(result, indent=2))
    (HERE / "audit_gap.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
