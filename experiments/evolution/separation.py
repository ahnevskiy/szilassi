"""Integer proof for separated sections. See note 34.

The box coordinates and fixed-point convention are those of global_bound.
The exclusion tests below are independent of its recursion and cover.
"""

from collections import Counter
from itertools import pairwise
from math import isqrt, prod

from .global_bound import D0, N2, PI, E, N, R, asin, atan, cd

if not __debug__:
    raise RuntimeError("Run without -O so the certificate checks are evaluated.")

TARGET = 74 * N // 100
CUTOFF = 997954166954


def exclude(lo, hi, target=TARGET):
    """An exclusion code, or zero to subdivide. The lower endpoint of s is positive."""
    # Six scalars as in note 31. Lowercase and uppercase give lower and upper endpoints.
    lam, t, b, d, s, n = lo
    L, T, B, D, S, J = hi
    if s * (N - J) > 49 * J * N or lam * D0 > B * (R + 1) or lam * D0 > D * (R + 1):
        return 1
    if T * (N - E) < E * (N - J):
        return 2
    if 50 * lam * t >= 19 * N2:
        return 3
    # Lower bound on beta and alpha beta
    m = N2 // L
    if m > S + (N - S) * T // N:
        z = (m - S) * N2 // (N2 - 2 * S * N + S * m)
        if z > 4 * E * E // N and (N - z) * (N - E) * T < E * N2 and 27 * z > 200 * T:
            return 4
        if (
            3 * z >= 2 * N
            and (N - z) * (N - E) * T < E * N2
            and E * N2 > T * z * (N - z)
        ):
            return 12
    else:
        z = 0
    if z > 4 * E * E // N and (N - z) * (N - E) * T < E * N2 and S < N:
        # Only alpha < beta. Estimate the first volume slice.
        # (1-s)^3 * (T/e) / (1-sT/(4e)) * max beta^2 (1-beta)/(1-s beta)
        # use 1-s below in denominators related to beta, derivative.
        ds = (3 * N + S) ** 2 - 16 * S * N
        ma = 4 * N2 // (3 * N + S + isqrt(ds) + 1)
        mb = cd(4 * N2, 3 * N + S + isqrt(ds))
        if S * T < 4 * E * N:
            mass = cd(
                4 * (N - s) ** 3 * T * mb * mb * (N - ma),
                (4 * E * N - S * T) * (N2 - S * mb) * N2,
            )
            if m > S + max(mass, cd((N - s) * T, N)):
                return 23
    # The upper bound A on V0 = 1-v is reused to bound the height of E.
    if S * N < E * n:
        return 14
    if (N - m) * (n * N + S * (N - n)) < (N - S) * (N - T) * n:
        return 16
    A = min(
        N - s,
        cd(S * (N - n), n) if n else N,
        isqrt(S * T) + 1,
        cd((N - E) * T * J, N * (N - J)) if J < N else N,
    )
    zmin = max(0, E - A)
    if zmin * N > (N - E) * T:
        return 5
    al = max(z, s * (N - A) * zmin // max(1, (N - s) * A + s * zmin))

    def impossible(W, f1=N, f2=N):
        # z > max z1, z2
        diff = cd(T * (N - E), N) - zmin * N // W
        if diff < 0:
            return True
        # The short edges AP and ED both restrict W
        if E * (J * N + s * (N - J)) * W > (W + S) * J * N * (W - zmin):
            return True
        if al <= T:
            return False
        tt = cd(T * z, al) if al >= 2 * T else T
        return E * (N - tt) ** 2 > diff * f1 * (N - z) and (
            27 * E * (al - T) ** 2 * z > 4 * diff * f2 * al * al
            or 4 * E * (al - T) ** 2 > diff * f2 * al
        )

    if impossible(N):
        return 6
    # H
    dx = isqrt(2 * N2 - 2 * N * (isqrt(N2 - (d * R // N) ** 2) + 1))
    cy = 2 * asin(d * R * z // (N * (isqrt(N2 - z * (N - z) * dx**2 // N2) + 1)))
    if J < N:
        cy += 2 * asin(d * R * (N - J) // (N * (N - J) + T * J))
    h = 8 * (PI + 1) - 4 * atan(2 * b * R // N) - cy
    # Omega bounds, all in Kunit
    ls = lam * s // N
    p = max(lam * ls // B, 3 * ls * ls * N2 // (B * (N2 + cd(D0 * ls, N) ** 2)))
    # Reuse the full projected norm instead of 1 in the first triangle.
    up = cd(D0 * L, N)
    loss = min(up, cd(4 * up**2 * N, 3 * b * d))

    def improve1(cap):
        value = min(N2, cap)
        den = value + isqrt(value**2 + 4 * (cd(D0 * ls, N) * N) ** 2) + 1
        return max(
            p,
            6 * ls * ls * N2 // (B * den),
            lam * ls * N // (B * min(N, B + cd(S * N, R))),
        )

    p = improve1(cd(3 * (B + cd(S * D, N)) ** 2, 4))
    f = (D + T) * n + B * (N - n)
    p2 = lam * lam * n * N // (B * f)
    p3 = p2 * s * (N - T) // (N * min(N, B + cd(S * N, R)))
    c = max(D, 2 * T)
    ka = 50 * lam * t // c + p + p3 + (c - 2 * T) * p2 // c
    if ka * N > h * target:
        return 7
    if n > 0:
        q = min(N, ls * (N - T) * n // (n * N + s * (N - n)))
        kp = 24 * q * q // N
        if (50 * lam * t + (c - 2 * T) * kp) * N > h * target * c:
            return 8
    # Omega2 + KQ
    r2 = 625 * t * b // N
    if 3 * (b + (N - A) * d // N) ** 2 <= 4 * N2 + 8 * N * loss or d < 2 * T:
        r2 = min(r2, 25 * lam * isqrt(t * N2 // D) // (N + t))
    U = 625 * t * b * N // (N + t) ** 2
    VV = 25 * lam * isqrt(t * N2 // D) // (N + t)
    if U:
        r2 = max(r2, U - cd(max(0, U - VV) ** 2, U))
    kb = p + p3 + r2
    if kb * N > h * target:
        return 9
    # Treat two possible signs of B' dot D' separately.
    # held excludes a nonpositive dot. posbad excludes a positive dot.
    alt_p = improve1(
        cd(3 * max(abs(b - cd(S * D, N)), abs(B - s * d // N)) ** 2, 4) + 2 * S * loss
    )
    held = (alt_p + p3 + (625 * t * b // N if d >= 2 * T else r2)) * N > h * target
    # K_Q alone for a nonpositive dot product
    qneg = 625 * t * b // (2 * N)
    if not held:
        eta = cd(4 * up * N, 3 * b)
        par = isqrt(max(0, d * d - eta**2))
        along = par + (N - J) * b // J - T if J else 0
        if along > 0:
            den = 2 * along * (d + par)
            qneg = max(qneg, 625 * t * b * den // (N * (den + eta**2)))

        def simple(y):
            return cd((y * (D + T) + (N - y) * B) * N, y * N + s * (N - y))

        f0 = max(simple(n), simple(J))
        kpa = alt_p * b * N // (S * f0)
        held = (
            max(
                kpa + qneg,
                alt_p + p2 + p3 + qneg,
                50 * lam * t // c + (c - 2 * T) * kpa // c,
                50 * lam * t // c + alt_p + p3 + (c - 2 * T) * p2 // c,
            )
            * N
            > h * target
        )
    posbad = (
        3 * (b + (N - A) * d // N) ** 2 > 4 * N2 + 8 * N * loss
        or (d * n) ** 2 > (T * n + B * (N - n)) ** 2 + (cd(4 * D0 * L, 3 * b) * n) ** 2
    )
    if held and posbad:
        return 18
    if posbad:
        p = alt_p
        ka = 50 * lam * t // c + p + p3 + (c - 2 * T) * p2 // c
        r2 = max(r2, p2 + qneg, 625 * t * b // N if d >= 2 * T else 0)
        kb = p + p3 + r2
        if max(ka, kb) * N > h * target:
            return 26

    if held:
        # Bound CD by projecting C into the section.
        sig = b * R // N
        v = N - A
        if v > 0:
            H0 = lam * D0 // (B * (R + 1) // N + 1)
            rv = isqrt(max(0, (d * R // N) ** 2 - cd(up * N, sig) ** 2))
            left = sig + v * rv // N
            capY = N2 - left**2 - (v * H0 // N) ** 2
            if capY < 0:
                return 24
            base = isqrt(N2 - sig**2) + 1
            X0 = max(sig, dx - A)
            ycap = (
                isqrt(
                    cd((base + isqrt(capY) + 1) * N, v) ** 2 + cd(D * (R + 1), X0) ** 2
                )
                + 1
            )
            eta = E - cd(A * min(N, ycap), N)
            if eta > zmin:
                al2 = max(al, s * (N - A) * eta // max(1, (N - s) * A + s * eta))
                if al2 > T:
                    du = cd((N - E) * T, N) - eta
                    if (
                        E * (N - T) ** 2 > du * N * (N - z)
                        and 4 * E * (al2 - T) ** 2 > du * al2 * N
                    ):
                        return 25

        # Positive dot. Bound |F| using cancellation.
        # G(n)=|n D-(1-n)b| with the cross term restored.
        def norm(y):
            return max(abs(y * D - (N - y) * b), abs(y * d - (N - y) * B)) ** 2 + cd(
                8 * y * (N - y) * loss * N, 3
            )

        fmax = isqrt(max(norm(n), norm(J))) + 1 + T * J
        # F(n) norm convex, evaluate at both endpoints
        p2 = max(p2, lam * lam * n * N // (B * fmax))
        p3 = p2 * s * (N - T) // (N * min(N, B + cd(S * N, R)))
        ka = 50 * lam * t // c + p + p3 + (c - 2 * T) * p2 // c
        kb = p + p3 + r2
        if max(ka, kb) * N > h * target:
            return 13
    # K_Q alone for either sign of the dot product, using T_0 and |F|.
    qdir = 0
    zeta = (N - J) * b // J - D - T if J else 0
    if zeta > 0:
        qdir = 625 * t * b * zeta // (N * (zeta + D + cd(D * T * N, b * R)))
    if posbad:
        qdir = max(qdir, qneg)
    if s and p:
        # Full K_P. The maximum of the norm divided by a positive affine
        # function is bounded by the maximum of the endpoint bounds.
        def quotient(y):
            top = (isqrt(norm(y)) + 1 if held else y * D + (N - y) * B) + T * y
            return cd(top * N, y * N + s * (N - y))

        fcap = max(quotient(n), quotient(J))
        fullkp = p * b * N // (S * fcap)
        ka = max(
            ka,
            50 * lam * t // c + (c - 2 * T) * fullkp // c,
            fullkp + qdir,
            p + p2 + p3 + qdir,
        )
        if ka * N > h * target:
            return 19
    # Partition by the normalized length of C-prime. First rule out
    # an obtuse angle at the pair N, C-prime.
    if U:
        cap = min(N2, cd(3 * (B + cd(S * D, N)) ** 2, 4))
        if posbad:
            cap = min(
                cap,
                cd(3 * max(abs(b - cd(S * D, N)), abs(B - s * d // N)) ** 2, 4)
                + 2 * S * loss,
            )
        occ = 6 * lam * ls * N // (5 * B * max(1, up))
        ca = 2 * asin(d * R * z // (N * (isqrt(N2 - z * (N - z) * dx**2 // N2) + 1)))
        if (occ + p3 + r2) * N > h * target:
            # dot N,C' positive
            for cu, cl in (
                (100, 85),
                (85, 75),
                (75, 65),
                (65, 55),
                (55, 40),
                (40, 25),
                (25, 0),
            ):
                NQ = R * cl // 100
                vv = 25 * lam * isqrt(t * N2 * 100 // (D * cu)) // (N + t)
                q2 = max(r2, U - cd(max(0, U - vv) ** 2, U))
                hq = h - max(0, 2 * asin(al * NQ // N) - ca)
                if (p + p3 + q2) * N > hq * target:
                    continue
                # Resolve C-D in the basis w,x and the unit normal.
                if A and zmin < E and T < 3 * E:
                    topy = cd((cu * (N // 100) + D) * N, b)
                    height = cd(up * N * N, b * R)
                    ycap = isqrt(topy**2 + height**2) + 1
                    if ycap < N:
                        eta = max(zmin, E - cd(A * ycap, N))
                        al2 = max(
                            al, s * (N - A) * eta // max(1, (N - s) * A + s * eta)
                        )
                        du = cd((N - E) * T, N) - eta
                        if du < 0 or (
                            al2 > T
                            and E * (N - T) ** 2 > du * N * (N - z)
                            and 4 * E * (al2 - T) ** 2 > du * al2 * N
                        ):
                            continue
                if (
                    max(fullkp + qdir, 50 * lam * t // c + (c - 2 * T) * fullkp // c)
                    * N
                    > hq * target
                ):
                    continue
                q2 = max(q2, p2 * 100 // cu + qdir)
                pmax = isqrt(cap) + 1
                if (
                    max(p, lam * ls * 100 * R // (B * pmax * cu))
                    + max(p3, p2 * s * (N - T) * R // (N2 * pmax))
                    + q2
                ) * N > hq * target:
                    continue
                if not cl:
                    break
                proj = isqrt(cap) + 1 - s * NQ // N
                if proj < 0:
                    continue
                pmax = isqrt(proj * proj + cd(up * N, NQ) ** 2) + 1
                delta = max(0, s * NQ // N - pmax)
                c1 = max(
                    improve1(cap - delta**2), lam * ls * 100 * R // (B * pmax * cu)
                )
                c3 = p2 * s * (N - T) * R // (N2 * pmax) if pmax else 0
                if (c1 + max(p3, c3) + q2) * N <= hq * target:
                    break
            else:
                return 22
    if z:
        X = max(d * R // N, dx - A)
        # Use the upper bound L <= X+t in (8) of note 31.
        gap = h * target // N - p - p3 - (c - 2 * T) * p2 // c
        assert gap >= 0
        X = max(X, 50 * lam * t * N // (c * (gap + 1)) - T)
        # Both entries in the second minimum in (9) of note 31 use X+t.
        gap = h * target // N - p - p3
        X = max(
            X,
            min(
                625 * t * b // (gap + 1) - T,
                25 * lam * isqrt(t * N2 // D) // (gap + 1) - T,
            ),
        )
        # homogeneous improvement
        upsi = 625 * t * b // (N + t)
        vpsi = 25 * lam * isqrt(t * N2 // D) // N
        if upsi:
            psi = upsi - cd(max(0, upsi - vpsi) ** 2, upsi)
            X = max(X, psi * N // (gap + 1) - T)
        if X > N:
            return 17
        # From the sharper lengths XL in K_Q
        qneed = max(qdir, qneg if posbad else 0)
        if qneed:
            X = max(X, qneed * N // (gap + 1))
        if X > N:
            return 17
        amb = cd(B * (R + 1), X)
        prev1 = prev2 = N
        for W in W_GRID:
            if W**2 <= (N - X) ** 2 + amb**2:
                continue
            mp = isqrt(W * W - amb * amb)
            f1 = min(N, isqrt(max(N - z * X // N, N - mp) ** 2 + amb**2) + 1)
            f2 = min(N, isqrt(max(N - z * mp // N, N - X) ** 2 + amb**2) + 1)
            if impossible(W, prev1, prev2):
                prev1, prev2 = f1, f2
                if impossible(N, f1, f2):
                    return 10
                phi = cd(amb * N, mp)
                h = min(h, 6 * (PI + 1) + min(2 * phi, cd((PI + 1) * amb, W)) - cy)
                lm = min(N, isqrt(N2 + T * T - 2 * t * X * mp // N) + 1)
                kc = 50 * lam * t * N // (c * lm) + p + p3 + (c - 2 * T) * p2 // c
                if max(kc, kb) * N > h * target:
                    return 11
            else:
                break
    return 0


W_GRID = tuple(
    i * N // 100
    for i in [10, 12, 15, 18, 22, 27, 33, 40, 47, 54, 61, 68, 75, 82, 89, 96]
)


def measure(lo, hi):
    return prod(y - x for x, y in zip(lo, hi))


def cover(s0, s1, target=TARGET):
    """Certify the entire closed slab or raise with its first unresolved cell."""
    assert 0 < s0 < s1 <= N and 0 < target <= TARGET
    domain = (
        (N, 0, 6 * N // 100, 6 * N // 100, s0, 0),
        (15 * N, 375 * N // 1000, N, N, s1, N),
    )
    stack = [(*domain, 0)]
    counts = Counter()
    mx = area = 0
    weights = (1, 130, 7, 6, 8, 2)
    while stack:
        lo, hi, depth = stack.pop()
        mx = max(mx, depth)
        k = exclude(lo, hi, target)
        if k:
            counts[k] += 1
            area += measure(lo, hi)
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
    assert area == measure(*domain)
    return counts, mx, area


def constants():
    assert 15 * D0 > R + 1 and D0 * N > 6 * N // 100 * (R + 1)
    assert 8 * (PI + 1) * TARGET < 19 * N2
    assert 8 * (PI + 1) * (10**12 - CUTOFF) * 10000 < 516 * N * CUTOFF
    assert 2 * D0 * 41 * 10000 > 516 * (R + 1) * 100

    assert (10**12 - CUTOFF) * (R + 1) * N2 < CUTOFF * TARGET * 2 * D0 * E
    assert 2 * D0 * E * (55 * N // 100) * 99848 > 152 * (R + 1) * N2
    assert 2 * D0 * E * (60 * N // 100) * 99834 > 166 * (R + 1) * N2
    assert 2 * D0 * E * (60 * N // 100) * CUTOFF < (10**12 - CUTOFF) * R * N2


def slabs():
    """Adjacent closed ranges, including every common endpoint."""
    cuts = (5, 15, 25, 100, 150, 200, 300, 450, 600, 700, 800, 875, 920, 960, 1000)
    for left, right in pairwise(cuts):
        target = 55 if left < 25 else 60 if left < 100 else 74
        yield left * N // 1000, right * N // 1000, target * N // 100


def certify():
    constants()
    last = N // 200
    totals = Counter()
    for lo, hi, target in slabs():
        assert lo == last
        counts, depth, _ = cover(lo, hi, target)
        totals[target] += sum(counts.values())
        last = hi
        print(
            lo,
            hi,
            target,
            sum(counts.values()),
            depth,
            sorted(counts.items()),
            flush=True,
        )
    assert last == N
    print("Terminal boxes by threshold", sorted(totals.items()))
    return totals


if __name__ == "__main__":
    certify()
