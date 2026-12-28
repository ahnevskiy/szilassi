"""Interval proof and rational witness for docs/35-curvature-flat.md.

All box tests are on closed boxes. The two-variable curvature limit uses
the strict family and the lower bound in note 32, not a local fit to data.
Run with assertions enabled and the Python standard library.
"""

from decimal import Decimal as D
from decimal import localcontext
from fractions import Fraction as Q
from math import isqrt

from experiments.surfaces.verify import require, verify

from .check_angles import LABEL
from .check_flat_orders import metrics, projected_gap
from .check_limits import faces, volume
from .check_slices import EDGES, solve_rows
from .peak_intervals import PI, PRECISION, I, variables

E = I(".02")
with localcontext() as context:
    context.prec = PRECISION
    RHO = I(3).sqrt() / 2

CENTER = (D(".4885968513977088443150628"), D(".5819557158614254644318168"))
RADIUS = D("1e-22")


def coarse_bounds():
    """Check all numerical implications of the initial cutoff in section 2."""
    target = 18 / I("40.1")

    def cap(m):
        return (6 * PI + 4 * (1 / (2 * m)).atan()) * m * m * m

    low, high = I(".832"), (1 - E) * RHO
    require((cap(low) / 27).hi < target.lo, "area cutoff")
    p, y = I(".38"), I(".57", ".76")
    require((cap(high) * p * (1 - p) * 4 / 27).hi < target.lo, "height ratio")
    for value in (I(y.lo), I(y.hi)):
        require(
            (cap(high) * value * value * (1 - value) / 4).hi < target.lo, "width ratio"
        )
    q = I(".95")
    area = low / (1 - E)
    require((q * (1 - p * (1 - p) * q * q).sqrt()).hi < area.lo, "height sum")
    require(((RHO - low) / q).hi < D(".04"), "right endpoint")
    require((E + low * I(y.lo)).lo > D(".49"), "left section")
    require((I(".04") + high * I(y.hi) / q).hi < D(".72"), "right section")
    require((q * p).lo > D(".36"), "individual heights")
    gap = ((1 - p * (1 - p)).sqrt() - area) / I(".36")
    require(((1 - I(".62") * I(".62")).sqrt() - gap).lo > D(".70"), "abscissa below")
    require((1 - I(".36") * I(".36")).sqrt().hi < D(".94"), "abscissa above")
    require(((1 - 2 * p) / (2 * (1 - p * (1 - p)).sqrt())).hi < D(".14"), "side cap")


def objective(a, b, f, g, z, d):
    """The upper envelope of H times the geometric product."""
    n = (a - z) * g + (b - z) * f
    span = ((b - z) * (b - z) + g * g).sqrt()
    w = (1 - z) * (50 * span - 1)
    theta = (f / (a - d)).atan() + (g / (b - d)).atan()
    gamma = (g / (1 - b + w)).atan()
    delta = (g / (b + d * w / (1 - d))).atan()
    return (z - d) * (z - d) * n * f * g * (6 * PI + 2 * (theta - gamma - delta))


def inside(p, q, z):
    """Case q <= q*(p), where AD and BD both have length 1."""
    f, g = (1 - p) * q, p * q
    a, b = (1 - f * f).sqrt(), (1 - g * g).sqrt()
    return objective(a, b, f, g, z, E)


def outside(p, h, z, side):
    """Case q >= q*(p), reparametrized by h=sqrt(1-q^2)."""
    q = (1 - h * h).sqrt()
    f, g = (1 - p) * q, p * q
    if side == 1:
        a = (1 - f * f).sqrt()
        b = a + h
    else:
        b = (1 - g * g).sqrt()
        a = b + h
    return objective(a, b, f, g, z, E)


def reduced(p, z):
    q = RHO / (1 - p * (1 - p)).sqrt()
    return inside(p, q, z)


def second_derivatives(values):
    return reduced(*variables(variables(values)))


def passes(stage, box):
    if stage == 0:
        return inside(*variables(box)).d[1].lo > 0
    if stage in (1, 2):
        return outside(*variables(box), stage).d[1].lo > 0
    require(stage == 3, "unknown test")
    row1, row2 = second_derivatives(box).d
    a, b = row1.d
    c, d = row2.d
    return a.hi < 0 and d.hi < 0 and (a * d - b * c).lo > 0


def cover(stage, box):
    """Bisect the widest coordinate and retain the common face twice."""
    stack = [(box, 0)]
    count, depth = 0, 0
    while stack:
        box, level = stack.pop()
        if passes(stage, box):
            count += 1
            depth = max(depth, level)
            continue
        j = max(range(len(box)), key=lambda k: box[k].hi - box[k].lo)
        a, b = box[j].lo, box[j].hi
        mid = (a + b) / 2
        require(level < 20 and a < mid < b, "unresolved interval")
        for interval in (I(a, mid), I(mid, b)):
            stack.append((box[:j] + [interval] + box[j + 1 :], level + 1))
    return count, depth


def check_domains():
    p, z = I(".38", ".62"), I(".49", ".72")
    h = I("0", ".14")
    boxes = (
        [p, I(".95", "1"), z],
        [I(".38", ".5"), h, z],
        [I(".5", ".62"), h, z],
        [p, z],
    )
    return tuple(cover(stage, box) for stage, box in enumerate(boxes))


def root_box():
    """A maximum on this tiny box must be interior by the gradient signs."""
    center = tuple(map(I, CENTER))
    box = tuple(I(x - RADIUS, x + RADIUS) for x in CENTER)
    signs = second_derivatives(box)
    middle = reduced(*variables(center))
    for j in (0, 1):
        diagonal = signs.d[j].d[j]
        cross_term = signs.d[j].d[1 - j]
        gradient = middle.d[j]
        require(diagonal.hi < -3, "weak diagonal")
        require(D("-.2") < cross_term.lo <= cross_term.hi < D(".2"), "cross derivative")
        require(-RADIUS < gradient.lo <= gradient.hi < RADIUS, "center gradient")
    coefficient = 18 / signs.v.v
    require(
        D("40.01343772640198")
        < coefficient.lo
        <= coefficient.hi
        < D("40.01343772640199"),
        "unexpected coefficient",
    )
    return box, coefficient


def limit_geometry(box):
    """Metric check at the optimizer, including all seven limiting polygons."""
    p, z = box
    q = RHO / (1 - p * (1 - p)).sqrt()
    f, g = (1 - p) * q, p * q
    a, b = (1 - f * f).sqrt(), (1 - g * g).sqrt()
    u, v = 1 - z, 1 - E
    length = ((b - z) * (b - z) + g * g).sqrt()
    m = u * (length / E - 1)
    i, j = z / u, m * E / v
    r, sigma = I(".75"), 1 - I(".75") * j
    require(u.hi < min(r.lo, sigma.lo) <= max(r.hi, sigma.hi) < v.lo, "middle vertices")
    require(i.lo > j.hi > 0 and m.lo > 1, "denominators")
    require((a - z).lo > 0 and (b - z).lo > 0, "direction of the limiting normals")

    def point(param, ratio):
        return ((1 - param + b * ratio) / (1 + ratio), g * ratio / (1 + ratio))

    zero = I(0)
    pts = {
        "A": (a, -f),
        "B": (b, g),
        "C": (I(1), zero),
        "D": (zero, zero),
        "P": (z, zero),
        "E": (E, zero),
        "R": (1 - r, zero),
        "Q": point(v, r),
        "S": point(sigma, r),
        "G": point(u, u / m),
        "T": point(u, (i * r - z) / (i - j)),
        "U": point(v, (v - r) / (m - 1)),
        "X": (z, zero),
        "Y": point(v, v / m),
    }
    pts = {LABEL[name]: coords for name, coords in pts.items()}

    def dist2(x, y):
        dx, dy = [p - q for p, q in zip(pts[x], pts[y])]
        return dx * dx + dy * dy

    for name in "AB":
        require(dist2(LABEL[name], LABEL["C"]).hi < 1, "diameter")
    equal = {frozenset(LABEL[ch] for ch in key) for key in ("ED", "GX")}
    require(len(EDGES) == 21 and len(faces) == 7, "wrong boundary")
    seen = set()
    for x, y in EDGES:
        edge = frozenset((x, y))
        length2 = dist2(x, y)
        if edge in equal:
            seen.add(edge)
            require(length2.lo <= D(".0004") <= length2.hi, "active edge")
        else:
            require(length2.lo > D(".0025"), "insufficient edge margin")
    require(seen == equal, "both active edges needed")
    for cycle in faces.values():
        twice = sum(
            pts[x][0] * pts[y][1] - pts[x][1] * pts[y][0]
            for x, y in zip(cycle, cycle[1:] + cycle[:1])
        )
        require(
            twice.lo > D(".026") or twice.hi < D("-.026"), "insufficient area margin"
        )
    return m, i, j


def strict_witness():
    """A rational perturbation with positive height, checked independently."""
    a, b = Q(".85936729938124"), Q(".87253337992157")
    f, g = Q(".51135882191878"), Q(".48855450148638")
    z, e = Q(".58195571586143"), Q(".0200000001")
    u, v = 1 - z, 1 - e
    height = Q(1, 10**12)
    scale = 10**20
    length2 = (b - z) ** 2 + g**2
    length = Q(isqrt(length2.numerator * scale**2 // length2.denominator), scale)
    m = u * (length / e - 1)
    i = (1 + height) * z / u
    j = (1 - height) * m * e / v
    r = Q(".75")
    sigma = 1 - j * r
    require(0 < 1 / (1 + i) < u < min(r, sigma), "witness left order")
    require(max(r, sigma) < v < m / (m + j) < 1, "witness right order")
    rows = (
        (1, 1, -r, -r),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-1, -m, 0, 1),
        (0, 0, -v, 1 - v),
        (1, 0, 0, 0),
        (-i, -j, 1, 0),
    )
    points = {}
    for vertex, row in solve_rows(rows).items():
        first, second, third, fourth = row
        first *= height**3
        total = first + second + third + fourth
        points[vertex] = (
            (a * first + b * second + third) / total,
            (-f * first + g * second) / total,
            height * first / total,
        )
    model = {
        "vertices": {k: list(map(str, val)) for k, val in points.items()},
        "faces": faces,
    }
    result = verify(model, mode="strict")
    require(result["genus"] == 1 and result["saddleSignsExact"], "strict torus")
    require(
        set(points) - set(result["saddles"]) == {LABEL[ch] for ch in "ABCDPQ"},
        "positive vertices",
    )
    dia2, e2, a2 = metrics(points)
    require(e2 > Q(".02") ** 2 and a2 > Q(".01") ** 2, "witness thresholds")
    vol = volume(points)
    require(vol == Q(result["volume"]) > 0, "volume")
    tau = vol**2 / dia2**3
    bounds, _ = projected_gap(points, tau)
    require(
        Q("40.0134377") < bounds[0] <= bounds[1] < Q("40.0134378"),
        "witness coefficient",
    )
    return bounds


def certify():
    with localcontext() as ctx:
        ctx.prec = PRECISION
        coarse_bounds()
        counts = check_domains()
        box, coefficient = root_box()
        limit_geometry(box)
        return counts, coefficient


if __name__ == "__main__":
    domains, bound = certify()
    print("Subboxes and maximum depths:", domains)
    print("Optimal coefficient:", bound)
    print("Rational strict example:", tuple(map(float, strict_witness())))
