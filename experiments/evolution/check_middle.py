"""Close the complementary boxes to note 37. See note 38.

Run python -B -m experiments.evolution.check_middle. Lowercase and uppercase
are lower and upper endpoints in units of 1/N as in separation.py.
An exclusion code proves the whole closed box empty of competitors.
Zero means the box needs subdivision.
"""

from collections import Counter
from itertools import pairwise
from math import isqrt

from . import check_near, separation
from .global_bound import D0, N2, PI, E, N, R, asin, atan, cd

TARGET = separation.TARGET
W_GRID = separation.W_GRID


def exclude(lo, hi):
    if separation.exclude(lo, hi, TARGET):
        return 1
    lam, t, b, d, s, n = lo
    L, T, B, D, S, J = hi
    # (2)-(3) in note 31 and the volume test of note 38.
    m = N2 // L
    if m * N <= S * N + (N - S) * T:
        return 0
    z = (m - S) * N2 // (N2 - 2 * S * N + S * m)
    A = min(
        N - s,
        cd(S * (N - n), n) if n else N,
        isqrt(S * T) + 1,
        cd((N - E) * T * J, N * (N - J)) if J < N else N,
    )
    zmin = max(0, E - A)
    al = max(z, s * (N - A) * zmin // max(1, (N - s) * A + s * zmin))

    mu = (m - S) * N // (N - S)
    al = max(al, mu * N // (N - E))
    if not mu or al <= T:
        return 0
    c0 = (N2 - (N - E) * T) * n // (n * N + S * (N - n))

    def impossible(W, f1=N, f2=N):
        diff = cd(T * (N - E), N) - zmin * N // W
        if diff < 0:
            return True
        if E * (J * N + s * (N - J)) * W > (W + S) * J * N * (W - zmin):
            return True
        # Combine AP with PR, then check both possible orders in UY.
        wp = max(W, S)
        cmin = max(E * N // (wp + S), c0)
        au = N - (E * N + (wp - S) * cmin) // wp
        if au * (N - E) < mu * N:
            return True
        beta = max(z, mu * N // au)
        sqrtz = isqrt(z * N)
        if (
            E * (N - T) ** 2 * (N + diff) <= N * diff * f1 * (N - beta)
            and E * (N - T) * N <= T * (N - E - beta) * f1
        ):
            return False
        b2 = max(N // 2, sqrtz, beta)
        bh = max((N - E) // 2, sqrtz, beta)
        return E * (al - T) * (
            N * (al - T) + (N - T) * diff
        ) * N > diff * f2 * al * b2 * (N - b2) or E * (al - T) * N2 > T * f2 * bh * (
            N - E - bh
        )

    if impossible(N):
        return 2
    # Upper bound on H from (6) in note 31.
    dx = isqrt(2 * N2 - 2 * N * (isqrt(N2 - (d * R // N) ** 2) + 1))
    cy = 2 * asin(d * R * z // (N * (isqrt(N2 - z * (N - z) * dx**2 // N2) + 1)))
    if J < N:
        cy += 2 * asin(d * R * (N - J) // (N * (N - J) + T * J))
    h = 8 * (PI + 1) - 4 * atan(2 * b * R // N) - cy
    # Reuse the elementary estimates of notes 31 and 34.
    c = max(D, 2 * T)
    upper = min(N, B + cd(S * N, R))
    p = lam * lam * s // (B * upper)
    p2 = lam * lam * n * N // (B * ((D + T) * n + B * (N - n)))
    p3 = p2 * s * (N - T) // (N * upper)
    base = p + p3 + (c - 2 * T) * p2 // c

    def frac(y):
        return cd(((D + T) * y + B * (N - y)) * N, y * N + s * (N - y))

    kp = max(p + p2 + p3, p * b * N // (S * max(frac(n), frac(J))))
    base = max(base, (c - 2 * T) * kp // c)
    # X <= rho^2 b d / Delta. The other length L is bounded above by lm.
    dmax = min(N, cd(3 * B * D * N, 4 * lam * D0))
    X = max(d * R // N, b * R // N, dx - A)
    f1 = f2 = N
    lm = N
    for W in W_GRID + (N,):
        # Necessary lower bounds for L and X.
        # One unit added to the floored slack gives a strict upper bound.
        gap = h * TARGET // N - base
        if gap < 0 or (gap + 1) * c * lm < 50 * lam * t * N:
            return 3
        ell = 50 * lam * t * N // (c * (gap + 1))
        X = max(X, (ell - T) * N // (N - T))
        if X > dmax:
            return 4
        if not impossible(W, f1, f2):
            break
        if W == N:
            return 2
        # W is now a lower bound. Refine H, L, f1 and f2 by (11) in note 31.
        amb = cd(B * (R + 1), X)
        if W * W <= (N - X) ** 2 + amb**2:
            continue
        mp = isqrt(W * W - amb**2)
        f1 = min(f1, isqrt(max(N - z * X // N, N - mp) ** 2 + amb**2) + 1)
        f2 = min(f2, isqrt(max(N - z * mp // N, N - X) ** 2 + amb**2) + 1)
        h = min(h, 6 * (PI + 1) + min(2 * cd(amb * N, mp), cd((PI + 1) * amb, W)) - cy)
        lm = min(lm, isqrt(dmax**2 + T**2 - 2 * t * X * mp // N) + 1)
    return 0


# Endpoints in thousandths of s. Boxes may overlap on their boundary.
CUTS = (5, 25, 45, 65, 80, 100)
SPLIT = 7 * N
N_MIN = N // 21


def domains(left, right):
    """Cover r <= 20, and all r when s >= .025 and lambda >= 7."""
    assert 5 <= left < right <= 100 and not left < 25 < right
    lower = (N, 0, D0, D0, left * N // 1000, N_MIN)
    upper = (15 * N, 3 * N // 8, N, N, right * N // 1000, N)
    if right <= 25:
        yield lower, upper
    else:
        yield lower, (SPLIT,) + upper[1:]
        yield (SPLIT,) + lower[1:5] + (0,), upper


def check_join():
    """Check all seams with notes 33, 34 and 37 in exact units."""
    separation.constants()
    assert N % 1000 == 0 and check_near.N % 1000 == 0
    assert TARGET == 74 * N // 100 and check_near.C == separation.CUTOFF == 997954166954
    assert check_near.R_MIN == 20 and N_MIN * 21 <= N and SPLIT == 7 * N
    assert CUTS[0] == 5 and CUTS[-1] == 100 and 25 in CUTS
    assert all(a < b for a, b in pairwise(CUTS))
    assert len(check_near.STRIPS) == 2
    for (sides, cuts), bounds in zip(
        check_near.STRIPS, ((5, 25, 10, 150), (25, 100, 10, 70))
    ):
        assert (sides[0], sides[-1], cuts[0], cuts[-1]) == bounds
        assert all(a < b for seq in (sides, cuts) for a, b in pairwise(seq))
    last = N // 10
    for lo, hi, target in separation.slabs():
        if target == TARGET:
            assert lo == last and hi > lo
            last = hi
    assert last == N


def cover(left, right):
    stack = [(lo, hi, 0) for lo, hi in domains(left, right)]
    total = sum(separation.measure(lo, hi) for lo, hi, _ in stack)
    counts = Counter()
    mx = area = 0
    weights = (1, 130, 7, 6, 8, 2)
    while stack:
        lo, hi, depth = stack.pop()
        mx = max(mx, depth)
        k = exclude(lo, hi)
        if k:
            counts[k] += 1
            area += separation.measure(lo, hi)
            continue
        widths = [(y - x) * w for x, y, w in zip(lo, hi, weights)]
        widths[0] = widths[0] * 2 * N // lo[0]
        if lo[5] < N // 32:
            widths[5] *= 5
        if lo[2] < N // 4:
            widths[2] *= 2
        j = widths.index(max(widths))
        mid = (lo[j] + hi[j]) // 2
        if mid == lo[j] or depth > 105:
            raise ArithmeticError(f"unresolved box {lo} {hi}")
        stack.append((lo, hi[:j] + (mid,) + hi[j + 1 :], depth + 1))
        stack.append((lo[:j] + (mid,) + lo[j + 1 :], hi, depth + 1))
    assert area == total
    return counts, mx, area


def certify():
    check_join()
    totals = Counter()
    for left, right in pairwise(CUTS):
        counts, depth, _ = cover(left, right)
        totals.update(counts)
        print(
            left, right, sum(counts.values()), depth, sorted(counts.items()), flush=True
        )
    print("Terminal boxes", sum(totals.values()), sorted(totals.items()))
    return totals


if __name__ == "__main__":
    certify()
