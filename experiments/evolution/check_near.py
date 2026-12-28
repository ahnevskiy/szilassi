"""Prove the two exclusions in note 37 using integer outward rounding.

Run with assertions enabled from the repository root
    python -B -m experiments.evolution.check_near
"""

from itertools import pairwise
from math import isqrt

from .exclude_dr import PI_DOWN, PI_UP, sqrt_up
from .exclude_dr import N as SCALE
from .exclude_dr import ceildiv as cd

if not __debug__:
    raise RuntimeError("Run without -O.")

N = 10**10
N2 = N * N
E = N // 50
PI = 31415926535
RT = isqrt(2 * N2)
RT3 = isqrt(3 * N2) + 1
C = 997954166954
# Each row contains the cuts in 1000*s and 10*Lambda, respectively.
STRIPS = (
    ((5, 10, 25), (10, 15, 20, 25, *range(30, 151, 10))),
    ((25, 35, 50, 65, 80, 100), (10, 15, 20, 25, 30, 40, 50, 60, 70)),
)
R_MIN = 20
assert PI * SCALE <= PI_DOWN * N <= PI_UP * N <= (PI + 1) * SCALE
assert 8 * (PI + 1) * (10**12 - C) * 10000 < 516 * C * N
assert 516 * RT3 < 4 * 224 * N
assert 2240 < 6 * 374


def asin_lower(x):
    return max(x, PI // 4 + x * RT // N - N, PI // 3 + 2 * x - RT3)


def asin_upper(x):
    # arcsin(x) <= x/sqrt(1-x**2) in the interior.
    assert 0 <= x <= N
    if x == N:
        return cd(PI + 1, 2)
    return min(cd(PI + 1, 2), cd(x * N, isqrt(N2 - x * x)))


def rejection(lo, hi, sign, data):
    """Return a positive reason code or zero if the box needs subdivision.

    Lowercase u,v,h,a,b,y and their capitals denote lower and upper
    bounds. The h interval is for the auxiliary height j0/(uv sin phi).
    h0 is a lower bound for the actual height of C above ABO.
    """
    u, v, h = lo
    U, V, H = hi
    s, S, delta, T, Z, prod, volume, Rmin = data
    rstar = Rmin
    z = Z
    H = min(H, cd(sqrt_up(4 * N2 - max(u, v) ** 2), 2))
    if h > H or U * V * H < volume * N2:
        return 1
    sl = volume * N**3 // (U * V * H)
    su = min(N, cd(volume * N**3, u * v * h))
    y, Y = isqrt(N2 - su * su), sqrt_up(N2 - sl * sl)
    if sign < 0:
        y, Y = -Y, -y
    dia = min(N, 2 * sqrt_up(N2 - h * h))
    A = min(dia, U * N // prod + 1)
    B = min(dia, V * N // prod + 1)
    if not min(A, B):
        return 2
    a = max(u, delta * (N - z) * N // (B * su))
    b = max(v, delta * (N - z) * N // (A * su))
    if a > A or b > B:
        return 2
    length = min(
        N,
        sqrt_up(
            cd(
                max(
                    (i * i + j * j) * N - 2 * i * j * y for i in (u, U) for j in (v, V)
                ),
                N,
            )
        ),
    )
    # rho and rstar are lower bounds. eta and z are upper bounds.
    rho = a * N2 // (B * T)
    assert rho > 0
    for _ in range(5):
        h0 = max(h, delta * (N - z) * N2 // (A * B * su))
        if (2 * h0) ** 2 + max(a, b) ** 2 > 4 * N2:
            return 3
        eta = min(cd(T * N2, a * rstar), cd(N**4, b * rho * rstar))
        z = min(z, cd(T * N, rstar), cd(A * eta, N))
        z = min(z, cd(max(0, A - E * N // (N + eta)) * eta, N))
        g = E - z
        # PR and q >= b*s*rstar/(1+s*rstar), then AP and QS.
        gap = E * b * rstar // (N2 + b * rstar) - cd(
            S * V * N2, (N - z) * (N2 + S * rstar)
        )
        gap = max(gap, b * s * rstar // (N2 + s * rstar) - V)
        ap = E * b // (b + S)
        b = max(b, v + gap + ap)
        if b > B:
            return 4
        B = min(B, cd(U * V * N, a * prod))
        if b > B:
            return 4
        A = min(A, cd(U * V * N, b * prod))
        if b > Y:
            A = min(A, cd(b * Y + sqrt_up(N**4 - b * b * (N2 - Y * Y)), N))
        a = max(a, u + E * N // (N + eta))
        if a > A:
            return 5
        rstar = max(rstar, (v + gap - cd(A * N, rho)) * N2 // (S * (B - v - gap)))
        if eta >= N:
            continue
        # Two angular estimates at D. The second uses a single pair
        # of rays and also applies when z/g is too large for arcsin.
        loss = (
            0
            if y <= 0
            else max(0, 2 * asin_lower(h0) - 2 * sqrt_up(cd(N2 * (N - y), N + y)))
        )
        angle = 6 * (PI + 1) - loss - 2 * asin_lower(max(u, v) * h0 // N)
        if y > 0:
            phi = 2 * sqrt_up(cd(N2 * (N - y), N + y))
            coarse = (
                6 * (PI + 1)
                + 2 * phi
                - 2 * asin_lower(max(u, v) * h0 // N)
                - 2 * asin_lower(h0 * u // (u + z))
            )
        else:
            coarse = 8 * (PI + 1)
        if z < min(g, u):
            angle = min(
                8 * (PI + 1),
                angle + 2 * asin_upper(cd(z * N, g)) + 2 * asin_upper(cd(z * N, u)),
            )
        else:
            angle = 8 * (PI + 1)
        angle = min(angle, coarse)
        omega = s * h0 * h0 * delta // (min(2 * B, RT3) * (delta + S) * N)
        theta = cd(angle * (10**12 - C) - omega * C, 2 * C)
        if rho < N or h0 * h0 * (N + rho) ** 2 < 4 * rho * N**3:
            theta += asin_upper(eta)
        if theta <= 0:
            return 6
        if theta >= N:
            continue
        rho = max(rho, y + sl * (2 * N2 - theta * theta) // (2 * N * theta))
        w = rho * v // N
        if w <= u:
            continue
        # Upper bound in the UY test, with optional ST and chi terms.
        cap = A
        use = w > 2 * N and gap >= 0 and g > 0
        if g >= V:
            return 7
        if use and (rho * (v + gap) - A * N) * (N - v) > rho * (V - g) * (N - v - gap):
            cap = A - A * max(0, E - cd((A - u) * N2, A * rstar)) // N
        pmax = cap - E * N // (N + eta)
        if pmax <= u:
            return 8
        if (pmax - u) * length < E * (w - u):
            return 9
        if use:
            W0 = (rho * (v + gap) - pmax * N) * (N - v) // ((N - v - gap) * N)
            chi = max(
                0,
                g * (cap - U) * N // (cap * (V - g))
                - cd(U * (cap - pmax) * N, cap * W0),
            )
            if cd((pmax - u) * N, w - u) - chi * N // (N + chi) < E * N // length:
                return 10
    return 0


def cell(lam, top, left, right):
    """Bound t, z, J and alpha*beta on a closed parameter rectangle."""
    assert 10 <= lam < top <= 150 and 5 <= left < right <= 100
    rmin = R_MIN
    s, S = left * N // 1000, right * N // 1000
    delta = 3 * lam * N // 500
    T = cd(374 * N, 100 * lam)
    Z = cd(T, rmin)
    vol = 3 * (10 * N2 - top * (S * N + Z * T)) // (500 * (N - S))
    prod = vol * 500 // (3 * top)
    if 10 * N2 > top * (S * N + (N - S) * T):
        prod = max(prod, (10 * N - top * S) * N // ((N - 2 * S) * top + 10 * S))
    assert min(vol, prod) > 0
    return s, S, delta, T, Z, prod, vol, rmin * N


def cover(data):
    """Cover both signs of cos(phi) by bisection into closed boxes."""
    w = data[-2]
    leaves = area = mx = 0
    for sign in (-1, 1):
        stack = [((w, w, w), (N, N, N), 0)]
        while stack:
            lo, hi, d = stack.pop()
            mx = max(mx, d)
            if rejection(lo, hi, sign, data):
                leaves += 1
                area += (hi[0] - lo[0]) * (hi[1] - lo[1]) * (hi[2] - lo[2])
                continue
            k = max(range(3), key=lambda j: hi[j] - lo[j])
            if d > 65 or hi[k] - lo[k] < 2:
                raise ArithmeticError(f"unresolved box {lo} {hi} {sign}")
            m = (lo[k] + hi[k]) // 2
            stack.append((lo[:k] + (m,) + lo[k + 1 :], hi, d + 1))
            stack.append((lo, hi[:k] + (m,) + hi[k + 1 :], d + 1))
    assert area == 2 * (N - w) ** 3
    return leaves, mx


def certify(sides, cuts):
    count = leaves = depth = 0
    for left, right in pairwise(sides):
        for lam, top in pairwise(cuts):
            n, d = cover(cell(lam, top, left, right))
            count += 1
            leaves += n
            depth = max(depth, d)
    return count, leaves, depth


if __name__ == "__main__":
    for sides, cuts in STRIPS:
        count, leaves, depth = certify(sides, cuts)
        print(
            f"1000*s in [{sides[0]}, {sides[-1]}], 10*Lambda in [{cuts[0]}, {cuts[-1]}], r_* >= {R_MIN} | {count} cells, {leaves} leaves, max depth {depth}",
            flush=True,
        )
