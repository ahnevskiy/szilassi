"""Exact example and endpoint checks for docs/26-curvature-orders.md.

The continuous asymptotics are proved in the note. Here we re-evaluate the
limiting polygons and two rational families directly from the seven planes.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import isqrt

from experiments.surfaces.verify import cross, dot, pairs, require, sub, verify

from .check_angles import LABEL
from .check_limits import faces, volume
from .check_slices import EDGES, solve_rows, square
from .concentration import PI_HI, PI_LO, angle
from .short_edges import joint_points


def area_vectors(points):
    """Twice the oriented area of every boundary, including the flat limits."""
    result = []
    for i in range(7):
        wedges = (cross(points[a], points[b]) for a, b in pairs(faces[str(i)]))
        result.append(tuple(map(sum, zip(*wedges))))
    return result


def joint_areas():
    # At t=0 all c coordinates except C are zero. The area factor in
    # the AB plane is h and squared diameter is 2.
    for h in (Q(1, 10), Q(1, 1000)):
        vectors = area_vectors(joint_points(Q(0), h))
        areas = tuple(abs(vectors[i][2]) / (4 * h) for i in (0, 1, 4, 6))
        require(areas == (Q(1, 12), Q(1, 7), Q(1, 4), Q(1, 56)), "joint areas")
    vectors = area_vectors(joint_points(Q(0), Q(0)))
    require(all(square(vectors[i]) > 0 for i in (2, 3, 5)), "collapsed side face")
    return areas


def endpoint():
    """Abstract coordinates of the limit in 3.1, with D at the origin."""
    z = Q(0)
    # alpha=4/5, beta=2/5, p=5/6, I=3/2, q=4/5, R0=1/3, J=1/8.
    xy = {
        "A": (1, 0),
        "B": (0, 1),
        "D": (0, 0),
        "P": (Q(5, 6), 0),
        "R": (Q(4, 5), 0),
        "Q": (0, Q(4, 5)),
        "S": (0, Q(56, 65)),
        "T": (0, 1),
        "E": (0, 0),
        "X": (Q(3, 4), Q(1, 40)),
    }
    xy.update({key: (0, Q(2, 5)) for key in "GUY"})
    pts = {LABEL[key]: (Q(x), Q(y), z) for key, (x, y) in xy.items()}
    pts[LABEL["C"]] = (z, z, Q(1))
    require(len(EDGES) == 21 and len(pts) == 14, "wrong gluing")
    require(volume(pts) == Q(4, 75), "volume fraction")
    vectors = area_vectors(pts)
    areas = tuple(abs(vectors[i][2]) for i in (0, 1, 4, 6))
    require(areas == (Q(77, 150), Q(37, 60), Q(1), Q(9, 20)), "area factors")
    return pts


def corners(sign, h):
    require(sign in (-1, 1), "expected a sign")
    return ((Q(1, 2), 0, 0), (sign * Q(3, 8), h, 0), (0, 0, Q(4, 5)))


def embed(rows, basis):
    return {
        key: tuple(dot(w[:3], col) for col in zip(*basis)) for key, w in rows.items()
    }


def check_endpoint(sign):
    pts = embed(endpoint(), corners(sign, Q(0)))
    collapsed = {frozenset((i, j)) for i, j in EDGES if pts[i] == pts[j]}
    require(
        collapsed == {frozenset(LABEL[c] for c in edge) for edge in ("ED", "UY")},
        "different short edges",
    )
    vectors = area_vectors(pts)
    require(all(square(vectors[i]) > 0 for i in (2, 3, 5)), "triangle areas")


def coordinates(tau, epsilon):
    """Intersect the planes in (10), then check the coupling of ED and UY."""
    require(tau > 0 and epsilon > 0, "positive parameters required")
    k = tau / 5
    i, j = epsilon * Q(3, 2), epsilon * tau / 8
    rows = (
        (1, k, -1 / epsilon, -tau * Q(7, 15)),
        (0, 0, 1, -5 * epsilon),
        (0, 1, 0, 0),
        (Q(-1, 4), Q(-3, 2), 0, 1),
        (0, 0, 1, -epsilon * tau / 3),
        (1, 0, 0, 0),
        (-i, -j, 1, 0),
    )
    pts = solve_rows(rows)
    for vertex, weights in pts.items():
        vanishing = "".join(
            str(i) for i, row in enumerate(rows) if dot(weights, row) == 0
        )
        require(vanishing == vertex, "extra incidence")
    v = 1 / (1 + epsilon * tau / 3)
    alpha, beta = v / (v + Q(1, 4)), v / (v + Q(3, 2))
    t = (k + (1 - v) / epsilon + v * tau * Q(7, 15)) / (
        1 + (1 - v) / epsilon + v * tau * Q(7, 15)
    )
    a_u = pts[LABEL["U"]][0]
    a_y, b_y = pts[LABEL["Y"]][:2]
    z = pts[LABEL["E"]][0]
    tq = t * pts[LABEL["Q"]][1]
    slope = (1 - v + j) / (1 - v + i)
    lhs = (1 - t * beta / alpha) * (a_u - a_y)
    require(lhs == tq - z - (t - slope) * b_y, "segment identity")
    require(0 < lhs < (tq - z) * (1 - (1 - k) * b_y), "coupled lengths")
    return pts


def defect_interval(pts, vertex):
    neighbors = [b if a == vertex else a for a, b in EDGES if vertex in (a, b)]
    directions = [sub(pts[v], pts[vertex]) for v in neighbors]
    require(len(directions) == 3, "vertex degree")
    bounds = [angle(x, y) for x, y in combinations(directions, 2)]
    return 2 * PI_LO - sum(b for _, b in bounds), 2 * PI_HI - sum(a for a, _ in bounds)


def sample(sign, scale=1):
    """Verify an actual embedding for a=w=m and compare the expansions."""
    e, m = Q(1, 10**5 * scale**2), Q(1, 2048 * scale)
    tau, epsilon, h = 16 * e, (e * m) ** 2, 60 * m
    basis = corners(sign, h)
    pts = embed(coordinates(tau, epsilon), basis)
    model = {"vertices": {k: list(map(str, v)) for k, v in pts.items()}, "faces": faces}
    result = verify(model, mode="strict")
    require(result["genus"] == 1 and result["saddleSignsExact"], "strict torus")
    require(
        set(pts) - set(result["saddles"]) == {LABEL[c] for c in "ABCDPQ"},
        "positive vertices",
    )
    require(
        max(square(sub(a, b)) for a, b in combinations(pts.values(), 2)) < 1, "diameter"
    )
    lengths2 = {edge: square(sub(pts[edge[0]], pts[edge[1]])) for edge in EDGES}
    require(min(lengths2.values()) > e**2, "short edge")
    area2 = min(map(square, area_vectors(pts))) / 4
    require(area2 > m**2 and volume(pts) > m, "thresholds")
    require(volume(pts) == Q(result["volume"]), "signed volume")
    uy_slope = Q(3, 32) if sign == 1 else Q(33, 160)
    for edge, slope in (("ED", Q(1, 9)), ("UY", uy_slope)):
        length2 = lengths2[tuple(sorted(LABEL[k] for k in edge))]
        require(abs(length2 / (tau * slope) ** 2 - 1) < Q(1, 100), "edge expansion")
    sigma = h / 2
    require(abs(area2 / (sigma * Q(9, 40)) ** 2 - 1) < Q(1, 100), "area expansion")
    require(
        abs(volume(pts) / (sigma * Q(4, 5) * Q(4, 75)) - 1) < Q(1, 100),
        "volume expansion",
    )
    lo, hi = defect_interval(pts, LABEL["Q"])
    leading = 2 * tau * sigma / square(basis[1])
    require(Q(99, 100) * leading < lo <= hi < Q(101, 100) * leading, "defect at Q")
    # At P positivity is already certified by the trivalent turn signs.
    require(defect_interval(pts, LABEL["P"])[1] < lo / 1000, "defect at P")
    return lo, hi


def near_optimal_sample():
    """Short-edge example near (2). All supplied decimals are exact."""
    e, m = Q("0.0000000002"), Q("0.0001")
    tau, epsilon = Q("3.81475") * e, (e * m) ** 2
    alpha, beta = Q(".99998"), Q(".40392836")
    p, q = Q(".9999800004"), Q(".99999")
    phi = p / (1 - p)
    ell, n = (1 - alpha) / alpha, (1 - beta) / beta
    r = (1 - beta) ** 2 / (1 + (1 - beta) ** 2)
    i, j = Q("1.00003"), (1 - q) / 2
    require(
        i > ell * phi > 1 and (1 - q) * r / q < j < min(1 - q, n * r), "parameter box"
    )
    rows = (
        (1, tau * (1 - q), -1 / epsilon, -tau * (q - r)),
        (0, 0, 1, -epsilon * phi),
        (0, 1, 0, 0),
        (-ell, -n, 0, 1),
        (0, 0, 1, -epsilon * tau * r),
        (1, 0, 0, 0),
        (-epsilon * i, -epsilon * tau * j, 1, 0),
    )
    x = Q(".99997")
    pts = embed(
        solve_rows(rows),
        (
            (x / alpha, 0, 0),
            (x, Q("17.1525") * m / x, 0),
            (Q(".49999"), 0, Q(".86602")),
        ),
    )
    model = {"vertices": {k: list(map(str, v)) for k, v in pts.items()}, "faces": faces}
    result = verify(model, mode="strict")
    require(result["genus"] == 1 and result["saddleSignsExact"], "strict torus")
    require(
        set(pts) - set(result["saddles"]) == {LABEL[c] for c in "ABCDPQ"},
        "positive vertices",
    )
    require(
        max(square(sub(a, b)) for a, b in combinations(pts.values(), 2)) < 1, "diameter"
    )
    require(min(square(sub(pts[a], pts[b])) for a, b in EDGES) > e**2, "short edge")
    require(min(map(square, area_vectors(pts))) > 4 * m**2, "area")
    require(volume(pts) == Q(result["volume"]) > m, "volume")

    def defects(names):
        bounds = [defect_interval(pts, LABEL[key]) for key in names]
        return tuple(sum(values) for values in zip(*bounds))

    hlo, hhi = defects("ABCD")
    klo, khi = defects("PQ")
    require(0 < klo <= khi and 0 < hlo <= hhi, "defect sums")
    return klo / ((klo + hhi) * e * m), khi / ((khi + hlo) * e * m)


def constants():
    """Enclose both coefficients and the cutoff by positive rational intervals."""

    def f(u):
        return u**3 + 3 * u - 2

    lo, hi = Q(1, 2), Q(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    require(f(lo) < 0 < f(hi), "cubic root")
    scale = 10**18
    root = isqrt(3 * scale**2)
    r0, r1 = Q(root, 2 * scale), Q(root + 1, 2 * scale)
    first = (
        36 * (1 + 1 / hi**2) / (14 * PI_HI * r1 * (1 - lo)),
        36 * (1 + 1 / lo**2) / (14 * PI_LO * r0 * (1 - hi)),
    )
    cutoff = 3 * lo / (r1 * (1 - lo)), 3 * hi / (r0 * (1 - hi))
    second = 4 / (3 * PI_HI), 4 / (3 * PI_LO)
    return first, cutoff, second


def area_branch():
    """Enclose the second cutoff and two values of (16), one on each branch."""
    scale = 10**18
    root = isqrt(3 * scale**2)
    rho = Q(root, 2 * scale), Q(root + 1, 2 * scale)
    height_angle = 14 * PI_LO / 3, 14 * PI_HI / 3

    def loss(rate, h):
        beta = 3 / (3 + rate * h)
        return beta * (1 + 2 / (1 + (1 - beta) ** 2))

    def value(rate, h, total):
        factor = 1 + 3 / (rate * h)
        return 4 * rate * (factor + factor**3) / total

    def bisect(interval, equation):
        lo, hi = interval
        require(equation(lo)[1] < 0 < equation(hi)[0], "root not bracketed")
        for _ in range(48):
            mid = (lo + hi) / 2
            lower, upper = equation(mid)
            if upper < 0:
                lo = mid
            else:
                require(lower > 0, "unresolved derivative")
                hi = mid
        return lo, hi

    def at_rho(rate):
        return (
            2 * rho[0] / height_angle[1] - loss(rate, rho[0]),
            2 * rho[1] / height_angle[0] - loss(rate, rho[1]),
        )

    cutoff = bisect((Q(10), Q(100)), at_rho)
    left = value(10, rho[1], height_angle[1]), value(10, rho[0], height_angle[0])

    # Parametrize sin(theta) by t=tan(theta/2) for the interior critical point.
    def geometry(t):
        h = 2 * t / (1 + t**2)
        r = (1 - t**2) / (1 + t**2)
        a, b = angle((1, 0, 0), (r, h, 0))
        return h, r, 5 * PI_LO - b, 5 * PI_HI - a

    def at_100(t):
        h, r, a, b = geometry(t)
        return h / (r * b) - loss(100, h), h / (r * a) - loss(100, h)

    t0, t1 = bisect((Q(1, 4), Q(1, 2)), at_100)
    h0, _, _, top = geometry(t0)
    h1, _, bottom, _ = geometry(t1)
    require(h0 < h1 < rho[0], "height outside the interval")
    right = value(100, h1, top), value(100, h0, bottom)
    return cutoff, left, right


if __name__ == "__main__":
    print("Joint area coefficients:", joint_areas())
    for sign in (-1, 1):
        check_endpoint(sign)
        for scale in (1, 10):
            print(
                "Strict sample:",
                sign,
                scale,
                "K_Q",
                tuple(map(float, sample(sign, scale))),
            )
    print("Sample gap / (ew):", tuple(map(float, near_optimal_sample())))
    for name, interval in zip(
        ("volume coefficient", "cutoff", "area coefficient"), constants()
    ):
        print(name, tuple(map(float, interval)))
    for name, interval in zip(("second cutoff", "S(10)", "S(100)"), area_branch()):
        print(name, tuple(map(float, interval)))
