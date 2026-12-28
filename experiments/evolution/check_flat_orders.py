"""Rational flat examples for notes 30 and 32. No numerical optimizer.

The strict surfaces are built by diagonal projection of barycentric weights.
All geometric checks use rational coordinates. The two angle calculations use
independent enclosures, via atan of individual angles and products of half-angles.
"""

from decimal import localcontext
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt

from experiments.surfaces.verify import cross, det, dot, require, sub, verify

from .check_angles import LABEL
from .check_limits import faces, volume
from .check_orders import area_vectors, defect_interval
from .check_slices import EDGES, lerp, solve_rows, square
from .concentration import PI_HI, PI_LO, angle
from .decision import Intervals, contributions
from .peak_intervals import I


def planes(zeta=None):
    """Fixed-threshold example or a rational approximation to the sharp family."""
    if zeta is None:
        u, v = Q(".25"), Q(".9738")
        gamma, ell, m, i, j = map(Q, (".75", "1", "6.8", "3.01", ".18"))
        abscissa, c = Q(".866"), Q(".77")
    else:
        require(Q(0) < zeta < Q(1, 4), "expected 0 < zeta < 1/4")
        u, v = zeta, 1 - zeta
        gamma = zeta**2
        ell = j = 1 / (2 * gamma)
        i = m = 1 / gamma**2
        abscissa = Q(".8660254037844386")
        c = 2 * abscissa / 3
    r, sigma = ell * gamma, 1 - j * gamma
    require(0 < ell / (ell + i) < u < min(r, sigma), "left plane order")
    require(max(r, sigma) < v < m / (m + j) < 1, "right plane order")
    rows = (
        (1, 1, -gamma, -gamma),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-ell, -m, 0, 1),
        (0, 0, -v, 1 - v),
        (1, 0, 0, 0),
        (-i, -j, 1, 0),
    )
    return rows, u, v, abscissa, c


def project(t, zeta=None):
    rows, u, v, a, c = planes(zeta)
    vertices = ((a, Q(-1, 2), t), (a, Q(1, 2), 0), (c, 0, 0), (0, 0, 0))
    weights = solve_rows(rows)
    points = {}
    for vertex, row in weights.items():
        vanishing = "".join(
            str(i) for i, plane in enumerate(rows) if dot(plane, row) == 0
        )
        require(vanishing == vertex, "extra incidence before projection")
        if vertex == LABEL["A"]:
            points[vertex] = vertices[0]
            continue
        r = (t**3 * row[0], *row[1:])
        points[vertex] = tuple(dot(r, col) / sum(r) for col in zip(*vertices))
    return points, vertices, u, v


def metrics(pts):
    diameter2 = max(square(sub(x, y)) for x, y in combinations(pts.values(), 2))
    edge2 = min(square(sub(pts[i], pts[j])) for i, j in EDGES) / diameter2
    area2 = min(map(square, area_vectors(pts))) / (4 * diameter2**2)
    require(min(edge2, area2) > 0, "zero metric limit")
    return diameter2, edge2, area2


def limiting_defect(pts, vertex):
    neighbors = [b if a == vertex else a for a, b in EDGES if vertex in (a, b)]
    directions = [sub(pts[v], pts[vertex]) for v in neighbors]
    lo, hi = 2 * PI_LO, 2 * PI_HI
    for x, y in combinations(directions, 2):
        if square(cross(x, y)):
            a, b = angle(x, y)
        elif dot(x, y) > 0:
            a = b = Q(0)
        else:
            require(dot(x, y) < 0, "zero direction")
            a, b = PI_LO, PI_HI
        lo, hi = lo - b, hi - a
    return lo, hi


def limiting_sum(pts):
    """Recheck the total at higher precision for changes below 1e-17."""
    bounds = [limiting_defect(pts, LABEL[ch]) for ch in "ABCD"]
    lo, hi = map(sum, zip(*bounds))
    with localcontext() as ctx:
        ctx.prec = 100
        pi = 4 * I(1).atan()
        total = 8 * pi
        for ch in "ABCD":
            v = LABEL[ch]
            rays = [
                sub(pts[b if a == v else a], pts[v]) for a, b in EDGES if v in (a, b)
            ]
            for x, y in combinations(rays, 2):
                sq = square(cross(x, y))
                cosine = dot(x, y)
                if sq == 0:
                    arc = I(0) if cosine > 0 else pi
                elif cosine == 0:
                    arc = pi / 2
                else:
                    tangent2 = Q(sq, cosine**2)
                    arc = (I(tangent2.numerator) / tangent2.denominator).sqrt().atan()
                    if cosine < 0:
                        arc = pi - arc
                total = total - arc
        result = Q(total.lo), Q(total.hi)
        require(lo <= result[0] <= result[1] <= hi, "limiting angle disagreement")
        return result


def limit(zeta=None):
    pts, (a, b, c, d), u, v = project(Q(0), zeta)
    dia2, e2, a2 = metrics(pts)
    if zeta is None:
        require(dia2 == 1 and e2 == Q(".020174") ** 2, "wrong diameter or length")
        require(a2 > Q(".0175") ** 2, "wrong area")
    w = lerp(c, d, u)
    nz = cross(sub(b, w), sub(a, w))[2]
    cz = cross(sub(a, c), sub(d, c))[2]
    dz = cross(sub(b, c), sub(c, d))[2]
    require(nz < 0 and cz < 0 and dz < 0, "normals not aligned")
    if zeta is None:
        require((nz, cz, dz) == (Q("-.2885"), Q("-.385"), Q("-.385")), "normal values")
    require(pts[LABEL["P"]] == w and pts[LABEL["E"]] == lerp(c, d, v), "intercepts")
    q = pts[LABEL["Q"]]
    qb, qu = sub(b, q), sub(pts[LABEL["U"]], q)
    require(square(cross(qb, qu)) == 0 and dot(qb, qu) < 0, "not antipodal at Q")
    # Replace the height at A by 1. Other points keep their limiting heights.
    lifted = {**pts, LABEL["A"]: (*a[:2], Q(1))}
    require(6 * volume(lifted) == (v - u) * abs(dz), "limiting volume fraction")
    lo, hi = limiting_sum(pts)
    factor = 18 * dia2**3 / (abs(nz * cz * dz) * (v - u) ** 2)
    return factor / hi, factor / lo


def flat_lower_bounds():
    """Constants with free length in the limit and with length 1/50."""
    scale = 10**19
    root = isqrt(3 * scale**2)
    l, h = Q(root, scale), Q(root + 1, scale)
    free = 324 * l / (5 * PI_HI), 324 * h / (5 * PI_LO)

    l, h = 49 * l / 100, 49 * h / 100
    a = angle((1, 0, 0), (2 * h, 1, 0))[0]
    b = angle((1, 0, 0), (2 * l, 1, 0))[1]
    fixed = (486 / (h**3 * (6 * PI_HI + 4 * b)), 486 / (l**3 * (6 * PI_LO + 4 * a)))
    return free, fixed


def projected_gap(pts, tau):
    """Calculate q/(1-q), then recover the finite gap using note 30."""
    with localcontext() as ctx:
        ctx.prec = 300

        def exact(x):
            r = Q(x)
            return I(r.numerator) / r.denominator

        data = {v: tuple(map(exact, p)) for v, p in pts.items()}
        h, k = contributions(Intervals(), data)
        x, y = (s / (1 + c) for c, s in (h, k))
        scale = exact(tau)
        q = y / (y + scale)
        require(x.lo > 0 and x.hi < 1 and q.lo > 0 and q.hi < 1, "projection range")
        odds = q / (1 - q)
        ratio = (scale * odds).atan() / x.atan()
        gap = ratio / ((1 + ratio) * scale)
        leading = odds / x.atan()
        require(gap.hi < leading.lo, "atan linearization")
        return (Q(gap.lo), Q(gap.hi)), (Q(leading.lo), Q(leading.hi))


def sample(t, zeta=None):
    require(t > 0, "positive height required")
    pts, (a, b, c, d), u, v = project(t, zeta)
    model = {
        "vertices": {k: list(map(str, val)) for k, val in pts.items()},
        "faces": faces,
    }
    report = verify(model, mode="strict")
    require(report["genus"] == 1 and report["saddleSignsExact"], "strict torus")
    require(
        set(pts) - set(report["saddles"]) == {LABEL[ch] for ch in "ABCDPQ"},
        "positive vertices",
    )
    dia2, e2, a2 = metrics(pts)
    if zeta is None:
        require(e2 > Q(".02") ** 2 and a2 > Q(".01") ** 2, "length or area")
    vol = volume(pts)
    require(vol == Q(report["volume"]) > 0, "volume")
    delta = abs(det(sub(a, d), sub(b, d), sub(c, d)))
    require(abs(6 * vol / delta - (v - u)) < t**2, "volume fraction expansion")
    tau = vol**2 / dia2**3
    require(e2 > tau, "wrong scale")
    gap, leading = projected_gap(pts, tau)

    def defects(names):
        bounds = [defect_interval(pts, LABEL[key]) for key in names]
        return tuple(sum(values) for values in zip(*bounds))

    hlo, hhi = defects("ABCD")
    klo, khi = defects("PQ")
    # The exact turn signs in verify give a second lower bound of 0 on K.
    # The individual-angle enclosures alone become wide for small heights.
    klo = max(klo, Q(0))
    require(0 <= klo < khi and 0 < hlo <= hhi, "defect resolution")
    direct = klo / ((klo + hhi) * tau), khi / ((khi + hlo) * tau)
    require(
        direct[0] <= gap[0] <= gap[1] <= direct[1], "inconsistent angle calculations"
    )
    return gap, leading


if __name__ == "__main__":
    for bounds in flat_lower_bounds():
        print("Lower bound:", tuple(map(float, bounds)))
    for z, power in ((None, 5), (Q(1, 10), 6), (Q(1, 100), 12), (Q(1, 1000), 18)):
        print("Limit, zeta =", z, tuple(map(float, limit(z))))
        t = Q(1, 10**power)
        gap, leading = sample(t, z)
        print(
            "  Height",
            t,
            "gap / volume^2",
            tuple(map(float, gap)),
            "projected",
            tuple(map(float, leading)),
        )
