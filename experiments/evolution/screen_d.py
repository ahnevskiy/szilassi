"""Integer outer enclosure for a possible competitor on the D boundary.

See note 29. All lengths, sines, cosines, angles and ratios in this file
are scaled by N unless a product still has its factors of N. A split
retains its common boundary in both children. No floating-point arithmetic.
"""

from fractions import Fraction as Q
from math import isqrt

from .exclude_dr import PI_UP, E, N, W, asin_down, ceildiv, sqrt_up

LEVEL = 9754 * N // 10
ONE = N * N


def residual(
    lo,
    hi,
    sign,
    a_cap=N,
    refined=False,
    amin=0,
    c_cap=N,
    extra=0,
    gmin=None,
    p_cap=N,
    sigma=0,
    ratio=0,
    *,
    edge=E,
    six_volume=W,
    level=LEVEL,
):
    """Upper bound on ET/ES - EX/ES - e/ES. Negative discards the box.

    Defaults are those of note 29. Note 33 uses weaker positive thresholds
    on some lengths and volume. The threshold on TX is unchanged.
    """
    if gmin is None:
        gmin = edge
    u, v, h = lo
    U, V, H = hi
    m = max(u + edge, v + 2 * edge)
    H = min(H, ceildiv(sqrt_up(4 * ONE - m * m), 2))
    if h > H or U * V * H < six_volume * ONE:
        return -1
    sl = six_volume * N**3 // (U * V * H)
    su = min(N, ceildiv(six_volume * N**3, u * v * h))
    y, Y = isqrt(ONE - su * su), sqrt_up(ONE - sl * sl)
    if sign < 0:
        y, Y = -Y, -y
    A = min(a_cap, 2 * sqrt_up(ONE - h * h))
    b = v + 2 * edge
    if b > Y:
        A = min(A, ceildiv(b * Y + sqrt_up(N**4 - b * b * (ONE - Y * Y)), N))
    if A <= u:
        return -1
    L = min(
        N,
        sqrt_up(
            ceildiv(
                max(
                    (i * i + j * j) * N - 2 * i * j * y for i in (u, U) for j in (v, V)
                ),
                N,
            )
        ),
    )
    if not L:
        return -1
    if refined:
        # Project D onto the two base rays and use AD, BD <= 1.
        assert (
            sign == 1
            and y > 96 * N // 100
            and h >= 82 * N // 100
            and amin >= 99 * N // 100
        )
        if A < amin:
            return -1
        assert b >= 9798 * N // 10000 and 33 * N // 100 <= u <= U <= 46 * N // 100
        low = (
            (c_cap * c_cap + amin * amin - ONE) // (2 * amin)
            + (c_cap * c_cap + b * b - ONE) // (2 * b)
            + extra
        )
        H = min(H, sqrt_up(c_cap * c_cap - low * low * N // (2 * (N + Y))))
        if h > H or U * V * H < six_volume * ONE:
            return -1
        sl = six_volume * N**3 // (U * V * H)
        Y = sqrt_up(ONE - sl * sl)
        # Sum of the two angles at C, then the angle at D facing CS.
        sine = isqrt(ONE - ceildiv((ONE - h * h) * (N + Y), 2 * N))
        ds = sqrt_up(ONE - 2 * edge * v)
        cosine = ceildiv(ONE + ds * ds - v * v, 2 * ds)
        sin_v = isqrt(ONE - cosine * cosine)
        phi = sqrt_up(ceildiv(4 * ONE * (N - y), N + y))
        correction = six_volume * six_volume * N**2 * 1000 // (2 * U * V * L * 684)
        angle = (
            6 * PI_UP + phi - 2 * asin_down(sine) - 2 * asin_down(sin_v) - correction
        )
    else:
        z = max(u, v)
        arg = z * h // sqrt_up(ONE - edge * z)
        if arg > N:
            return -1
        loss = (
            0
            if y <= 0
            else max(0, 2 * asin_down(h) - sqrt_up(ceildiv(4 * ONE * (N - y), N + y)))
        )
        angle = 6 * PI_UP - loss - 2 * asin_down(arg)
    assert angle > 0 and gmin < v
    R = max(ratio, y + level * sl // angle)
    if R * v <= 2 * ONE:
        return N
    # Envelope for r and p. The stronger bound requires the ray to point
    # into the nonnegative quadrant of (CA, CB) coordinates.
    r = A
    if (R * (v + edge) - A * N) * (N - v) > R * (V - edge) * (N - v - edge):
        r = A - edge if A >= N - edge else A - A * edge // N
    p = min(r - edge, p_cap)
    if p <= u:
        return -1
    # W0=(R q-p)(b-v)/(b-q). In the refined box g can be bounded below
    # separately. The negative term is independent of g.
    w0 = (R * (v + edge) - p * N) * (N - v) // ((N - v - edge) * N)
    w0 = w0 * (N + sigma) // N
    assert w0 > 0
    x = max(
        0, gmin * (r - U) * N // (r * (V - gmin)) - ceildiv(U * (r - p) * N, r * w0)
    )
    et = ceildiv((p - u) * ONE, R * v - u * N)
    if y > 0 and 2 * U < p:
        denominator = (
            min((v * y - i * N) * i for i in (u, U))
            + six_volume * level * ONE // (angle * H) * N
        )
        if denominator > 0:
            et = min(et, ceildiv((p - U) * U * ONE, denominator))
    return et - x * N // (N + x) - E * N // L


def vec(*ints):
    """Fixed point coordinates specified in ten-thousandths."""
    return tuple(i * N // 10000 for i in ints)


FULL = ((W, W, W), (N - E, N - 2 * E, N))
OUTER = (vec(3300, 9400, 8200), vec(4600, 9600, 8700))
MID = (vec(3600, 9570, 8610), vec(4100, 9600, 8660))
INNER = (vec(3730, 9590, 8635), vec(4000, 9600, 8652))


def cover(domain, sign=1, target=None, **options):
    """Exclude the entire domain, or certify strict containment in target.

    The physical upper bound on v is retained, including equality.
    """
    stack = [domain]
    nodes = 0
    while stack:
        lo, hi = stack.pop()
        nodes += 1
        if target:
            start, end = target
            if (
                all(x > y for x, y in zip(lo, start))
                and hi[0] < end[0]
                and hi[1] <= end[1]
                and hi[2] < end[2]
            ):
                continue
        if residual(lo, hi, sign, **options) < 0:
            continue
        j = max(range(3), key=lambda k: hi[k] - lo[k])
        if (hi[j] - lo[j]) * 100000 < N:
            raise ArithmeticError(f"unresolved box {lo} {hi}")
        mid = (lo[j] + hi[j]) // 2
        stack.append((lo, hi[:j] + (mid,) + hi[j + 1 :]))
        stack.append((lo[:j] + (mid,) + lo[j + 1 :], hi))
    return nodes


def certify():
    level = Q(997954166954, 10**12)
    tau = Q(194, 10000)
    assert 3 * Q(PI_UP, N) * (1 - level) / level < tau
    assert 2 * level / (1 - level) * (1 - tau * tau / 2) > Q(LEVEL, N)
    first = {"refined": True, "amin": 99 * N // 100}
    second = {"refined": True, "amin": 998 * N // 1000}
    third = {"refined": True, "amin": 999 * N // 1000}
    return {
        "obtuse": cover(FULL, sign=-1),
        "outer": cover(FULL, target=OUTER),
        "a > .99": cover(FULL, a_cap=99 * N // 100),
        "a > .998": cover(OUTER, **first, a_cap=998 * N // 1000),
        "middle": cover(OUTER, **second, target=MID),
        "a > .999": cover(MID, **second, a_cap=999 * N // 1000),
        "inner": cover(MID, **third, target=INNER),
        "c > .998": cover(INNER, **third, c_cap=998 * N // 1000),
        "sum of projection excesses < .003": cover(INNER, **third, extra=3 * N // 1000),
        "g < .02008": cover(INNER, **third, gmin=2008 * N // 100000),
        "p > .9593": cover(INNER, **third, p_cap=9593 * N // 10000),
        "sigma < .15": cover(INNER, **third, sigma=15 * N // 100),
        "ratio < 13.6": cover(INNER, **third, ratio=136 * N // 10),
    }


if __name__ == "__main__":
    counts = certify()
    for title, count in counts.items():
        print(title, count)
    print("Total nodes:", sum(counts.values()))
