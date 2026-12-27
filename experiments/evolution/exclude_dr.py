"""Independent fixed-point check of the D+R exclusion, using integer arithmetic only.
Lengths satisfy diameter=1. The box coordinates are u=CE, v=CS,
h=(3/50)/(u*v*sin(ACB)). Each integer endpoint represents endpoint/N.
See docs/23-curvature-exclusion.md for the underlying geometric inequalities.
"""

from fractions import Fraction as Q
from math import isqrt

N = 10**24
E = N // 50
W = 3 * E
GAP = 2 * E
TARGET = 975


def ceildiv(x, y):
    if y <= 0:
        raise ValueError("nonpositive denominator")
    return -((-x) // y)


def sqrt_up(n):
    v = isqrt(n)
    return v + int(v * v < n)


def atan_inv(q, m):
    total = sum(Q((-1) ** k, q ** (2 * k + 1) * (2 * k + 1)) for k in range(m))
    other = total + Q((-1) ** m, q ** (2 * m + 1) * (2 * m + 1))
    return min(total, other), max(total, other)


a, b = atan_inv(5, 25)
c, d = atan_inv(239, 8)
PI_DOWN = ((16 * a - 4 * d) * N) // 1
PI_UP = -((-((16 * b - 4 * c) * N)) // 1)
ROOT2_DOWN = isqrt(2 * N * N)
ROOT3_UP = sqrt_up(3 * N * N)


def asin_down(x):
    return max(x, PI_DOWN // 4 + (x * ROOT2_DOWN) // N - N, PI_DOWN // 3 + 2 * x - ROOT3_UP)


def bound(lo, hi, sign):
    u, v, h = lo
    U, V, H = hi
    m = max(u, v) + GAP
    H = min(H, ceildiv(sqrt_up(4 * N * N - m * m), 2))
    if h > H or U * V * H < W * N * N:
        return 0
    sl = W * N**3 // (U * V * H)
    su = min(N, ceildiv(W * N**3, u * v * h))
    c = isqrt(N * N - su * su)
    C = sqrt_up(N * N - sl * sl)
    if sign < 0:
        c, C = -C, -c
    A = min(N, 2 * sqrt_up(N * N - h * h))
    b = v + GAP
    if b > C:
        num = b * C + sqrt_up(N**4 - b * b * (N * N - C * C))
        A = min(A, ceildiv(num, N))
    T = A - GAP
    if T <= u:
        return 0
    L2 = max((p * p + q * q) * N - 2 * p * q * c for p in (u, U) for q in (v, V))
    L = min(N, sqrt_up(ceildiv(L2, N)))
    X = L * (T - u)
    Y = T * V - u * E
    if X <= 0 or Y <= 0:
        return 0
    Omega = ceildiv(X * Y, E * (X + Y))
    numer = (U + Omega) * N - min(v * c, V * c)
    if numer <= 0:
        return 0
    cot = ceildiv(numer * U * H, W * N * N)
    loss = 0
    if c > 0:
        phi = sqrt_up(ceildiv(4 * N * N * (N - c), N + c))
        loss = max(0, 2 * asin_down(h) - phi)
    z = max(u, v)
    arg = z * h // sqrt_up(N * N - GAP * z)
    if arg > N:
        return 0
    angle_bound = 6 * PI_UP - loss - 2 * asin_down(arg)
    return angle_bound * cot


def check(sign):
    queue = [((W, W, W), (N - GAP, N - GAP, N))]
    count = 0
    worst = 0
    depth_floor = N
    while queue:
        lo, hi = queue.pop()
        count += 1
        b = bound(lo, hi, sign)
        if b < TARGET * N * N:
            worst = max(worst, b)
            continue
        j = max(range(3), key=lambda j: hi[j] - lo[j])
        mid = (lo[j] + hi[j]) // 2
        if not lo[j] < mid < hi[j]:
            raise ArithmeticError("box resolution exhausted")
        depth_floor = min(depth_floor, hi[j] - lo[j])
        queue.append((lo[:j] + (mid,) + lo[j + 1 :], hi))
        queue.append((lo, hi[:j] + (mid,) + hi[j + 1 :]))
    print(
        "sign",
        sign,
        "checked",
        count,
        "nodes, upper bound times 10^12",
        ceildiv(worst * 10**12, N * N),
        "narrowest split x N",
        depth_floor,
    )
    return count, worst


def main():
    level = Q(997954, 10**6)
    a = Q(194, 10000)
    if not (
        3 * Q(PI_UP, N) * (1 - level) / level < a
        and 2 * level / (1 - level) * (1 - a * a / 2) > TARGET
        and 6 * Q(PI_UP, N) / (6 * Q(PI_UP, N) + Q(12, 100)) < level
    ):
        raise ArithmeticError("angle comparison failed")
    return check(-1), check(1)


if __name__ == "__main__":
    main()
