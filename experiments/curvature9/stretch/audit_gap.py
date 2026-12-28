"""Independent exact check of the 81 lower-bound certificates for Mizhaev V2.

Uses standard library plus the repository's surface data and exact verification.
No imports of gap.py, SymPy, special numerical packages, or angle routines.
Alternative coordinates from the base vertex 0, constrained least squares (KKT),
product-to-sum trigonometric identities, and Sylvester's criterion for the
spectral bound. All comparisons are rational. Decimal outputs are for display.
"""

import json
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from itertools import combinations as choose
from itertools import product
from math import ceil, factorial, floor, lcm
from pathlib import Path

from experiments.surfaces.verify import MODELS, det, load, verify

if not __debug__:
    raise RuntimeError("Run without -O")

HOME = Path(__file__).resolve().parent
ENERGY = HOME.parent / "energy"
CHECK = json.loads((ENERGY / "gap.json").read_text(encoding="utf-8-sig"))
LOWER = json.loads((ENERGY / "lower.json").read_text(encoding="utf-8-sig"))["mizhaev"]
NODES = range(8)
T = list(choose(NODES, 3))
AUX = [(0, 2, 7), (0, 5, 6), (1, 3, 6), (1, 4, 7)]
PERM = (7, 6, 4, 5, 3, 2, 0, 1)
DELTA = Q(1, 50)
WEIGHTS = (100, 10, 13, -18)  # divide by 400 for each of the 4 choices
assert tuple(CHECK["permutation"]) == PERM and Q(CHECK["delta"]) == DELTA
assert tuple(100 * Q(x) for x in CHECK["weights"]) == WEIGHTS


def label(t):
    return "".join(map(str, t))


def sign(x):
    assert x
    return 1 if x > 0 else -1


def matmul(A, B):
    columns = list(zip(*B))
    return [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in A]


def solve(A, B):
    n = len(A)
    M = [list(map(Q, a + b)) for a, b in zip(A, B)]
    for j in range(n):
        k = next(i for i in range(j, n) if M[i][j])
        M[j], M[k] = M[k], M[j]
        p = M[j][j]
        M[j] = [x / p for x in M[j]]
        for k, row in enumerate(M):
            if k != j and row[j]:
                M[k] = [x - row[j] * y for x, y in zip(row, M[j])]
    X = [row[n:] for row in M]
    assert matmul(A, X) == B
    return X


def coordinates():
    model = load(MODELS / "mizhaev.json")
    geo = verify(model)
    raw = [row[:3] for row in geo["planes"].values()]
    tr = [
        tuple(f for f, c in enumerate(model["faces"].values()) if str(v) in c)
        for v in range(1, 25)
    ]

    def ch(t):
        return sign(det(*(raw[i] for i in t)))

    assert all(ch(t) == LOWER["signs"][label(t)] for t in T)
    assert list(map(label, tr)) == LOWER["triples"]
    y = CHECK["target_areas"]
    assert CHECK["target_denominator"] == 24
    assert [y[label(t)] for t in tr] == LOWER["numerator"]
    assert [y[label(t)] for t in AUX] == [0] * 4
    # In a homogeneous solution, define z_ij=C_0ij da_0ij for i,j>0.
    # Then C_ijk da_ijk = z_jk-z_ik+z_ij (with z_0k=0), by the
    # tetrahedron identity for 0ijk. This directly describes the 21 coordinates.
    pairs = list(choose(range(1, 8), 2))
    Z = {}
    for i, j, k in T:
        Z[i, j, k] = [
            ch((i, j, k)) * (int(p == (j, k)) - int(p == (i, k)) + int(p == (i, j)))
            for p in pairs
        ]
    for q in choose(NODES, 4):
        ts = [q[:j] + q[j + 1 :] for j in range(4)]
        signs = [(-1) ** j * ch(t) for j, t in enumerate(ts)]
        rhs = 48 * signs[0] if len(set(signs)) == 1 else 0
        assert sum(a * y[label(t)] for a, t in zip(signs, ts)) == rhs
        assert all(sum(a * Z[t][i] for a, t in zip(signs, ts)) == 0 for i in range(21))
    # Minimize ||D z-x||^2 subject to R z=s. For consistent data the
    # minimum is zero. Invertibility of this KKT matrix gives uniqueness.
    D = [Z[t] for t in tr]
    R = [Z[t] for t in AUX]
    Dt = [list(r) for r in zip(*D)]
    K = [u + list(v) for u, v in zip(matmul(Dt, D), zip(*R))] + [r + [0] * 4 for r in R]
    rhs = [row + [0] * 4 for row in Dt] + [
        [0] * 24 + [int(i == j) for j in range(4)] for i in range(4)
    ]
    X = solve(K, rhs)[:21]
    assert matmul(X, D + R) == [[int(i == j) for j in range(21)] for i in range(21)]
    coeff = dict(zip(T, matmul([Z[t] for t in T], X)))

    def oriented(t):
        s = ch(t)
        key = tuple(sorted(t))
        return s * y[label(key)], tuple(s * x for x in coeff[key])

    return oriented


def atan_recip(n):
    parts = [(-1) ** k * Q(1, (2 * k + 1) * n ** (2 * k + 1)) for k in range(28)]
    return sum(parts), sum(parts[:-1])


def bound_pi():
    a, b = atan_recip(5)
    c, d = atan_recip(239)
    v = Q("3.141592653589793238462643383279")
    assert v < 16 * a - 4 * d < 16 * b - 4 * c < v + Q(1, 10**30)
    return v, v + Q(1, 10**30)


PI0, PI1 = bound_pi()
SCALE = 10**18


@lru_cache(None)
def trig(num):
    # Return sine and cosine at num*pi/24 using round-outward to 18 digits.
    # Taylor degree 35 with parity and exact pi error; reduce modulo 48 first.
    x = ((num + 24) % 48 - 24) * PI0 / 24
    err = PI1**36 / factorial(36) + (PI1 - PI0)

    def approx(k):
        a = sum((-1) ** ((j - k) // 2) * x**j / factorial(j) for j in range(k, 36, 2))
        return Q(floor((a - err) * SCALE), SCALE), Q(ceil((a + err) * SCALE), SCALE)

    return approx(1), approx(0)


def scale(q, interval):
    vals = [q * x for x in interval]
    return (min(vals), max(vals))


def cell(oriented, r, c):
    # The pairs are (ab,cd),(ac,db),(ad,bc). The reversed second
    # bracket in the middle column absorbs the alternating sign.
    labels = [3, 5, 6, 7, 0, 1, 2, 4]
    for _ in range(r):
        labels = [PERM[i] for i in labels]
    a, b, c0, d, *centers = labels
    i, j, k, m = [(a, b, c0, d), (a, c0, d, b), (a, d, b, c0)][c]
    value = Q(0)
    gradients = [[Q(0), Q(0)] for _ in range(28)]
    rows = []
    for p, w in zip(centers, WEIGHTS):
        u, Pu = oriented((p, i, j))
        v, Pv = oriented((p, k, m))
        rows.extend([(abs(w), Pu), (abs(w), Pv)])
        # sin U sin V = (cos(U-V) - cos(U+V))/2.
        for s in (-1, 1):
            sine, cosine = trig(u + s * v)
            value += scale(Q(-s * w, 800), cosine)[0]
            slope = scale(Q(s * w, 800), sine)
            amp = (
                min(x * y for x in (PI0, PI1) for y in slope),
                max(x * y for x in (PI0, PI1) for y in slope),
            )
            for g, x, y in zip(gradients, Pu, Pv):
                low, high = scale(x + s * y, amp)
                g[0] += low
                g[1] += high
    # Use common integral denominators for independent Gram tests.
    dd = lcm(*(x.denominator for _, row in rows for x in row))
    scalars = [(w, [int(x * dd) for x in row]) for w, row in rows]
    den = 400 * dd**2
    gram = [
        [sum(w * row[i] * row[j] for w, row in scalars) for j in range(24)]
        for i in range(24)
    ]
    diag = [sum(w * row[j] ** 2 for w, row in scalars) for j in range(24, 28)]
    return value, gradients, den, gram, diag


def positive_definite(M):
    # Fraction-free Bareiss elimination without pivoting. Each pivot
    # represents a leading principal determinant. Only upper triangle needed.
    old = 1
    for j in range(len(M)):
        p = M[j][j]
        assert p > 0
        for r in range(j + 1, len(M)):
            for c in range(r, len(M)):
                q, rem = divmod(p * M[r][c] - M[j][r] * M[j][c], old)
                assert rem == 0
                M[r][c] = q
        old = p


def max_square(u, v, delta=DELTA):
    assert u >= 0 and v >= 0
    if v != 0 and (5 * u) ** 2 <= (8 * v) ** 2 * delta:
        return (Q(4, 5) * delta * v + Q(5, 16) * u * u / v) ** 2
    return u * u * delta


def verify_case(items, cert):
    val = sum(t[0] for t in items)
    assert Q(cert["value_lo"]) <= val
    bounds = [
        (sum(t[1][j][0] for t in items), sum(t[1][j][1] for t in items))
        for j in range(28)
    ]
    u, v, ell, h, linear, quad, margin = [
        Q(cert[key])
        for key in ("u", "v", "ell", "h", "linear_hi", "quadratic_hi", "margin_lo")
    ]
    assert min(u, v, ell, h, linear, quad, margin) >= 0
    assert u * u >= sum(max(a * a, b * b) for a, b in bounds[:24])
    assert v >= max(0, max(-a for a, _ in bounds[24:]))
    den = lcm(*(t[2] for t in items))
    weights = [den // t[2] for t in items]
    assert h * h * den >= max(
        sum(w * t[4][j] for w, t in zip(weights, items)) for j in range(4)
    )
    # Check ell^2 I - M positive definite directly, independently of trace(M^16).
    L = ell * ell * den
    M = [
        [
            L.numerator * int(i == j)
            - L.denominator * sum(w * t[3][i][j] for w, t in zip(weights, items))
            for j in range(24)
        ]
        for i in range(24)
    ]
    positive_definite(M)
    assert linear**2 >= max_square(u, v)
    assert quad >= PI1**2 * max_square(ell, h) / 2
    assert margin <= Q(cert["value_lo"]) - linear - quad
    assert margin > Q(4893, 10**6)
    return margin


def main():
    derive = coordinates()
    table = {(r, c): cell(derive, r, c) for r, c in product(range(4), range(3))}
    scores = {}
    for choice in product(range(3), repeat=4):
        key = label(choice)
        cells = [table[i, n] for i, n in enumerate(choice)]
        scores[key] = verify_case(cells, CHECK["checks"][key])
    assert len(scores) == 81 and set(scores) == set(CHECK["checks"])
    worst = min(scores, key=scores.get)
    assert worst == "2222"
    assert Q(65, 12) + DELTA == Q(1631, 300)
    assert Q(1631, 300) - Q(38, 7) == Q(17, 2100)
    result = {
        "checked": len(scores),
        "worst": worst,
        "margin": str(scores[worst]),
        "gap_json_sha256": sha256((ENERGY / "gap.json").read_bytes()).hexdigest(),
    }
    (HOME / "gap-audit.json").write_bytes(
        (json.dumps(result, indent=2) + "\n").encode()
    )
    print(result, float(scores[worst]))


if __name__ == "__main__":
    main()
