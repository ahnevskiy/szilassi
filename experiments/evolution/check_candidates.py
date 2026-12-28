"""Rational checks and numerical controls for note 28. Standard library only.

Run python -B -m experiments.evolution.check_candidates from the repository root.
"""

from fractions import Fraction as Q
from itertools import product
from math import atan2, cos, pi, sin, sqrt
from random import Random

from experiments.surfaces.verify import cross, dot

from .check_angles import families
from .check_limits import det, params, realize, sub, volume

if not __debug__:
    raise RuntimeError("Run without -O so the rational checks are evaluated.")

# Use D as origin. This unimodular frame is only for determinant identities.
FRAME = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0))


def scalar_bounds():
    # The tangent to the convex polynomial on [0,1/2] bounds it from below.
    slope = Q(69, 500)
    assert slope**2 * Q(3, 4) < Q(3, 25) ** 2
    a = Q(223, 1000)
    value = slope * a + (1 - 2 * a) * (1 - a) ** 2 / 15
    derivative = slope + (-4 + 10 * a - 6 * a**2) / 15
    assert derivative > 0 and value - a * derivative > Q(53, 1000)
    cap = 8 * Q(22, 7)
    assert cap / (cap + Q(53, 1000)) < Q("0.997897")
    assert cap * (1 - Q("0.997954")) / Q("0.997954") < slope * Q(3, 8)

    # The two sides of the polynomial identity have degree at most
    # (2, 2, 3) in (u, k, x), so this Cartesian grid proves equality.
    for u, k, x in product(range(3), range(3), range(4)):
        U = 1 - u
        d = U * k + 49 * u * x
        q = U * (1 + x) + 49 * u * x * (2 * u - 1 + x)
        left = (1 + x) * (k + x) * (U + d) - U * (d + x * k) * (k + 2 * x)
        right = (
            x * q
            + k * (U * (1 + 2 * u * x - x**2) + 49 * u * x * (u + x))
            + U * u * k**2
        )
        assert left == right
    # Same check for the degree-four polynomial after r=y/(1+y).
    for y in range(5):
        r = Q(y, 1 + y)
        t = 49 * r**4 + 14 * r**3 - 48 * r**2 + 14 * r + 1
        assert t * (1 + y) ** 4 == 1 + y * (18 - 36 * y**2 + 30 * y**3)
    y = Q(4, 5)
    assert 18 - 36 * y**2 + 30 * y**3 == Q(258, 25)


def check_rays(u, k, gamma, delta):
    A, B, C, D = FRAME
    center = (0, 0, 1 - u)
    X, Y, Z = sub(A, center), sub(D, C), sub(B, center)
    f = gamma * (1 - u) + delta * u
    h = (k + f) / (1 + f)
    p = (gamma - delta) / (1 + f)
    assert h - (1 - u) * p == (k + delta) / (1 + f) > 0
    rays = [
        tuple((1 - h) * x for x in X),
        tuple((1 - u) * y - h * x for x, y in zip(X, Y)),
        tuple(z - h * x for x, z in zip(X, Z)),
    ]
    assert sub(rays[0], rays[1]) == sub(A, D)
    assert sub(rays[0], rays[2]) == sub(A, B)
    assert sub(rays[1], rays[2]) == sub(D, B)
    assert abs(det(*rays)) == (1 - u) * (1 - h)


def check_su(w, split):
    _, _, _, u, v, *_ = params(w)
    U, V, s = 1 - u, 1 - v, v - u
    k, gamma = w[5] / w[6], w[5] / U
    x = gamma * U
    a, b = gamma * V / (1 + gamma * V), gamma * V / (k + gamma * V)
    a_u, b_u = x / (1 + x), x / (k + x)
    pts = realize(w, FRAME, split)
    assert pts["023"][0] == a and pts["045"][1] == b
    assert pts["012"][0] == a_u and pts["016"][1] == b_u
    assert pts["346"] == pts["045"]
    z, beta, c = pts["136"][0], pts["135"][1], pts["246"][0]
    assert beta == u * gamma * V / (u * gamma * V + k * v)
    assert 0 < z <= a and 0 < c <= a and 0 < beta <= b_u
    ratio = s - U * a_u * b_u + V * c * b + a * b + z * s * (1 - b) * (b_u - beta)
    assert 6 * volume(pts) == ratio
    assert ratio <= s - U * a_u * b_u + a * (1 + V)
    if k <= Q(1, 2) and beta >= Q(1, 50):
        assert V >= U * k / (U * k + 49 * u * x)
        assert ratio <= U * (1 - k) / (1 + x) + (k + gamma * V) / (1 + gamma * V)
        return 1
    return 0


def check_spherical(rng):
    # A numerical cross-check of the two branches of (8), using the
    # interior angles instead of the half-angle formula in the proof.
    def norm(a):
        return sqrt(dot(a, a))

    def area(a, b, c):
        def angle(i, j, k):
            return atan2(abs(det(i, j, k)) * norm(i), dot(cross(i, j), cross(i, k)))

        return angle(a, b, c) + angle(b, c, a) + angle(c, a, b) - pi

    phi = rng.uniform(0.05, pi - 0.05)
    t = rng.uniform(0.01, 1)
    ratio = rng.uniform(0.1, 3)
    r = rng.uniform(-5, 200)
    h = rng.uniform(0.03, 1)
    azimuth = rng.uniform(-pi, pi)
    d = sqrt(1 - h * h)
    x = (1, 0, 0)
    w = (ratio * cos(phi), ratio * sin(phi), 0)
    axis = (d * cos(azimuth), d * sin(azimuth), h)
    B = cross(w, x)
    C, D = cross(axis, w), cross(x, axis)
    F = tuple(t * c + f - r * b for b, c, f in zip(B, C, D))
    n = (0, 0, 1)
    half = (area(n, C, F) + area(B, D, F)) / 2
    T = t * ratio

    def turn(q):
        return atan2(q * sin(phi), 1 - q * cos(phi))

    def tan_half(a):
        return norm(cross(a, n)) / (norm(a) + dot(a, n))

    def phase(length, angle):
        return atan2(length * sin(angle), 1 + length * cos(angle))

    z = tan_half(F)
    expected = phase(z * tan_half(C), turn(1 / T)) + phase(
        1 / (z * tan_half(D)), turn(T)
    )
    assert abs(expected - half) < 1e-10
    b = 2 * sqrt(T) / (1 + T)
    delta = abs(det(x, axis, w))
    h1 = delta / (sin(phi) * sqrt(ratio * norm(C) * norm(D)))
    assert h - 1e-12 <= h1 <= 1 + 1e-12
    for height in (h, h1):
        d = sqrt(max(0, 1 - height * height))
        q = (
            min(T, 1 / T)
            if height >= b
            else (d - 1 + height * b) / (d + 1 - height * b)
        )
        assert 0 < q <= min(T, 1 / T) + 1e-12
        assert half + 1e-10 >= turn(q)
        if height < b:
            assert 2 * half + 1e-10 >= height * b * sin(phi) / (1 + d)
    return int(h1 >= b)


def main():
    scalar_bounds()
    rng = Random(2026122806)

    def draw():
        return Q(rng.randrange(1, 63), 64)

    tested = 0
    for i in range(500):
        w = (
            draw(),
            draw(),
            Q(0),
            Q(1),
            draw(),
            4 * draw(),
            4 * draw(),
            10 * draw() if i % 2 else Q(0),
            Q(0),
        )
        tested += check_su(w, draw())
        check_rays(draw(), draw(), 3 * draw(), 4 * draw())
    assert tested > 0
    print("Scalar identities verified. Rational tests: 500 ray triples, 500 SU limits.")
    print("SU tests satisfying both scalar hypotheses:", tested)
    geometry = Random(2026122807)
    first = sum(check_spherical(geometry) for _ in range(1000))
    assert 0 < first < 1000
    print("Spherical tests, branches 1 and 2:", first, 1000 - first)
    remaining = [row for row in families() if row[0] in ("", "R", "S", "C", "D")]
    # Additional coincidences in note 22 can occur for C without i or D without m.
    extra = sum(
        (flag == "C" and not low_i) or (flag == "D" and not low_m)
        for flag, low_i, low_m in remaining
    )
    assert (
        len({row[0] for row in remaining}) == 5 and len(remaining) == 16 and extra == 4
    )
    print(
        "Remaining profiles: 5 angle patterns and at most",
        len(remaining) + extra,
        "contact patterns.",
    )


if __name__ == "__main__":
    main()
