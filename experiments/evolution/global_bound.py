"""Six-dimensional integer certificate for the global bound in note 31.

Run python -B -m experiments.evolution.global_bound with assertions on.
The six coordinates are (lambda, t, b, d, s, n). Each real endpoint x is
stored as the integer N*x. Lowercase letters in exclude() denote lower
endpoints, capitals denote upper endpoints (J for the upper end of n).
Integer return codes identify sufficient exclusions. Zero requests a split.
"""

from collections import Counter
from math import isqrt, prod

from .exclude_dr import PI_DOWN as PRECISE_PI
from .exclude_dr import PI_UP as PRECISE_UP
from .exclude_dr import N as SCALE
from .exclude_dr import ceildiv as cd

N = 10**8
N2 = N * N
R = isqrt(3 * N2 // 4)
E = N // 50
D0 = 3 * E
PI = 314159265
PI4 = PI // 4
PI3 = PI // 3
RT2 = isqrt(2 * N2)
RT3 = isqrt(3 * N2) + 1
TARGET = 47 * N // 100


def asin(x):
    return max(x, PI4 + x * RT2 // N - N, PI3 + 2 * x - RT3)


def atan(x):
    return asin(x * N // (isqrt(N2 + x * x) + 1))


def exclude(lo, hi):
    # Necessary inequalities from the section, the volume and the edges.
    lam, t, b, d, s, n = lo
    L, T, B, D, S, J = hi
    if s * (N - J) > 49 * J * N or lam * D0 > B * (R + 1) or lam * D0 > D * (R + 1):
        return 1
    if T * (N - E) < E * (N - J):
        return 2
    if 50 * lam * t >= 12 * N2:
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
    # Upper bound A on V0=1-v. Here m is a lower bound on 1/lambda.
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
    # al is a lower bound on alpha. zmin bounds |w| * alpha_hat_v below.
    al = max(z, s * (N - A) * zmin // max(1, (N - s) * A + s * zmin))

    def impossible(W, f1=N, f2=N):
        # W bounds |w| above. Try both orders of the two intercepts.
        diff = cd(T * (N - E), N) - zmin * N // W
        if diff < 0:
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
    # H. First bound |BD| below (dx), then the angles at C and D (cy).
    dx = isqrt(2 * N2 - 2 * N * (isqrt(N2 - (d * R // N) ** 2) + 1))
    cy = 2 * asin(d * R * z // (N * (isqrt(N2 - z * (N - z) * dx**2 // N2) + 1)))
    if J < N:
        cy += 2 * asin(d * R * (N - J) // (N * (N - J) + T * J))
    h = 8 * (PI + 1) - 4 * atan(2 * b * R // N) - cy
    # Bounds on the three areas divided by Kunit, as in note 24.
    # p, p2, p3 refer to the first, second and third triangles.
    ls = lam * s // N
    p = max(lam * ls // B, 3 * ls * ls * N2 // (B * (N2 + cd(D0 * ls, N) ** 2)))
    f = (D + T) * n + B * (N - n)
    p2 = lam * lam * n * N // (B * f)
    p3 = p2 * s * (N - T) // (N * min(N, B + cd(S * N, R)))
    c = max(D, 2 * T)
    ka = 50 * lam * t // c + p + p3 + (c - 2 * T) * p2 // c
    if ka * N > h * TARGET:
        return 7
    if n > 0:
        q = min(N, ls * (N - T) * n // (n * N + s * (N - n)))
        kp = 24 * q * q // N
        if (50 * lam * t + (c - 2 * T) * kp) * N > h * TARGET * c:
            return 8
    # Note 28, section 6. If the dot product must be nonpositive and
    # d >= 2t, the first angle bound is valid unconditionally.
    r2 = 625 * t * b // N
    upper = cd(D0 * L, N)
    loss = min(upper, cd(4 * upper**2 * N, 3 * b * d))
    if 3 * (b + s * d // N) ** 2 <= 4 * N2 + 8 * S * loss or d < 2 * T:
        r2 = min(r2, 25 * lam * isqrt(t * N2 // D) // (N + t))
    kb = p + p3 + r2
    if kb * N > h * TARGET:
        return 9
    # Treat two possible signs of B' dot D' separately.
    # If the first bound alone suffices, only a positive dot can remain.
    held = d >= 2 * T and (p + p3 + 625 * t * b // N) * N > h * TARGET
    if held:
        # Positive dot. Bound |F| using cancellation.
        # G(n)=|n D-(1-n)b| with the cross term restored.
        def norm(y):
            return max(abs(y * D - (N - y) * b), abs(y * d - (N - y) * B)) ** 2 + cd(
                8 * y * (N - y) * D0 * L, 3
            )

        fmax = isqrt(max(norm(n), norm(J))) + 1 + T * J
        # F(n) norm convex, evaluate at both endpoints
        p2 = max(p2, lam * lam * n * N // (B * fmax))
        p3 = p2 * s * (N - T) // (N * min(N, B + cd(S * N, R)))
        ka = 50 * lam * t // c + p + p3 + (c - 2 * T) * p2 // c
        kb = p + p3 + r2
        if max(ka, kb) * N > h * TARGET:
            return 13
    # Refine the geometry of the section at v for small b and positive z.
    if z and B < d:
        X = max(d * R // N, dx - A)
        # A necessary lower bound on |x| from (8) and the second inequality in (9).
        gap = h * TARGET // N - p - p3 - (c - 2 * T) * p2 // c
        assert gap >= 0
        X = max(X, 50 * lam * t * N // (c * (gap + 1)) - T)
        # For both branches of the minimum we may divide by |x| + t.
        gap = h * TARGET // N - p - p3
        assert gap >= 0
        X = max(
            X,
            min(
                625 * t * b // (gap + 1) - T,
                25 * lam * isqrt(t * N2 // D) // (gap + 1) - T,
            ),
        )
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
                if max(kc, kb) * N > h * TARGET:
                    return 11
            else:
                break
    return 0


W_GRID = tuple(
    i * N // 100
    for i in [10, 12, 15, 18, 22, 27, 33, 40, 47, 54, 61, 68, 75, 82, 89, 96]
)

DOMAIN = (
    (N, 0, 6 * N // 100, 6 * N // 100, 0, 0),
    (15 * N, 240 * N // 1000, N, N, N, N),
)


def measure(lo, hi):
    return prod(y - x for x, y in zip(lo, hi))


def certify():
    """Cover both children of every split, and check the total measure."""
    assert PI * SCALE <= PRECISE_PI * N < PRECISE_UP * N <= (PI + 1) * SCALE
    assert R * R < 3 * N2 // 4 < (R + 1) ** 2
    assert 8 * (PI + 1) * TARGET < 12 * N2
    assert 15 * D0 > R + 1 and D0 * N > 6 * N // 100 * (R + 1)
    assert 2 * D0 * E * TARGET * 9987 > (R + 1) * N2 * 13
    stack = [(*DOMAIN, 0)]
    counts = Counter()
    mx = area = 0
    weights = (1, 130, 7, 7, 8, 2)
    while stack:
        lo, hi, depth = stack.pop()
        mx = max(mx, depth)
        k = exclude(lo, hi)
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
    assert area == measure(*DOMAIN)
    return counts, mx, area


if __name__ == "__main__":
    counts, depth, _ = certify()
    print("Terminal boxes", sum(counts.values()), "maximum depth", depth)
    print("Counts by test", sorted(counts.items()))
    print("Global upper bound 99.87%")
