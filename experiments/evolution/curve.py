"""An interval proof of the global maximum on the 14-active boundary curve.
Run python -B -m experiments.evolution.curve. See docs/20-curvature-curve.md.
"""

from decimal import localcontext

from .peak_intervals import PI, PRECISION, D, I, Jet, variables


def rough_bounds():
    """Scalar rational comparisons used to place every competitor in the search rectangle."""
    from fractions import Fraction as Q

    e = Q(1, 50)
    s = Q(24, 25)
    threshold = Q(".99795")
    assert PI.hi * 17 < 54
    assert 18 * (1 - threshold) / threshold < Q(".037")
    angle = Q(".037") / 2
    assert angle / (1 - angle * angle / 2) < Q(".019")
    assert Q(".865") ** 2 < Q(3, 4)
    assert Q(".865") / Q(".019") - Q(1, 2) > 45
    assert 64 * Q(".07") ** 2 * 3 < 1
    assert Q(24, 45) < Q(".54")
    # q>45*x, k*z>3.15, z<=e+1/49+e/sqrt(3/4).
    assert e + Q(1, 49) + e / Q(".865") < Q(".064")
    factor = Q(1, 45) + 2 / (49 * Q("3.15"))
    assert 2 * e + Q(".064") * factor < Q(".043")
    assert Q(".043") * factor < Q(".002")
    assert Q(".038") - e - 2 * Q(".042") / (49 * Q("3.15")) > Q(".042") / 90
    assert (2 - Q(".54") ** 2) * s > 1 and s / 48 == e
    # r<=.962, and x<=.10 would contradict TM>=e.
    assert 64 * Q(".074") ** 2 * 3 * Q(".962") ** 2 < 1
    assert 64 * Q(".10") ** 2 * 3 * Q(".721") ** 2 < 1
    assert 1 - Q(".721") / Q(".962") < Q(".251")
    assert max((s - Q(".721")) ** 2, (s - Q(".962")) ** 2) + Q(".1") ** 2 < Q(".26") ** 2
    assert Q(".251") / (Q(".251") + s * (Q("3.33") - Q(1, 24))) < Q(".074")
    assert Q(".26") * Q(".074") < e
    print("Rational prefilter for C >= .99795 checked.")


with localcontext() as ctx:
    ctx.prec = PRECISION
    E = I(1) / 50
    S = I(24) / 25
    ZBOX = I(".038", ".042")
    BASE = I(1) / 49
    RATIO = I(1128) / 49


def plain(x):
    while isinstance(x, Jet):
        x = x.v
    return x


def upper_root(x, z):
    r = 1 / (8 * x * (3 - x * x).sqrt())
    length = ((S - r) * (S - r) + x * x * S * r).sqrt()
    ell = E / length
    Y = 1 - r / (1 - z)
    B = r * E / ((1 - z) * (1 - z + E))
    V = (1 + ell) * (Y + B) + 47 * ell
    A = RATIO * V
    b = (Y - BASE) * V - (1 + ell) * B * RATIO - Y * (47 + Y + B)
    c = B * ((1 + ell) * BASE - ell * Y)
    disc = b * b - 4 * A * c
    assert plain(Y).lo > 0 and plain(A).lo > 0 and plain(disc).lo > 0
    a = (-b + disc.sqrt()) / (2 * A)
    assert plain(a).lo > 0
    q = (1175 * a + 1) / 49
    return r, a, q


def choose_z(x, z):
    _r, a, q = upper_root(x, z)
    invk = z / ((1 - z) * q)
    W = E / (z * (1 - z + E))
    u = (1 - a) * (1 - W - 1 / (49 * q)) * z / (25 * a * (1 - z))
    v = (invk + u) / 49
    bu = u / (1 + u + v)
    cu = v / (1 + u + v)
    return E + cu + x * x * bu / 2 + (E * E - x * x * bu * bu * (1 - x * x / 4)).sqrt()


def score(x, z):
    r, _a, q = upper_root(x, z)
    c = (1 - x * x / 4).sqrt()
    theta = (2 * c / x).atan()
    p = x * x * r * S
    w = 1 - (r + S) / 2 + r * S
    den = w - p / 2
    assert plain(den).lo > 0
    phi = ((3 * (S - r) * (S - r) / 4 + p * (w - p / 4)).sqrt() / den).atan()
    kd = 2 * PI - (I(3).sqrt() * r / (2 - r)).atan() - (I(3).sqrt() * S / (2 - S)).atan() - phi
    H = 13 * PI / 3 - 2 * theta + kd
    den = q * (1 - z) - z + x * x / 2
    assert plain(den).lo > 0 and plain(H).lo > 0
    kp = 2 * (x * c / den).atan()
    return 1 / (1 + kp / H)


def contract(x):
    F = choose_z(*variables((x, ZBOX)))
    assert ZBOX.lo < F.v.lo < F.v.hi < ZBOX.hi, ("outside", x, F.v)
    assert -1 < F.d[1].lo <= F.d[1].hi < 1, ("not contracting", x, F.d[1])
    return F.v, F.d[1]


def fixed(x, n=4):
    z = ZBOX
    for _ in range(n):
        w = choose_z(x, z)
        z = I(max(z.lo, w.lo), min(z.hi, w.hi))
    return z


def derivatives(x, z, second=False):
    v = variables((x, z))
    if second:
        v = variables(v)
    F = choose_z(*v)
    C = score(*v)
    fx, fz = map(plain, F.d)
    slope = fx / (1 - fz)
    first = plain(C.d[0]) + plain(C.d[1]) * slope
    if not second:
        return first

    def along(d):
        return d.d[0].d[0] + (d.d[0].d[1] + d.d[1].d[0]) * slope + d.d[1].d[1] * slope * slope

    return first, along(C) + plain(C.d[1]) * along(F) / (1 - fz)


def cover(left, right, stride):
    x = left
    while x < right:
        end = min(x + stride, right)
        yield I(x, end)
        x = end


def hull(bounds):
    return I(min(o.lo for o in bounds), max(o.hi for o in bounds))


def precheck():
    x, y = D(".10"), D(".54")
    images = []
    ds = []
    for box in cover(x, y, D(".02")):
        im, d = contract(box)
        images.append(im)
        ds.append(d)
    image = hull(images)
    slope = hull(ds)
    assert D(".04005") < image.lo and image.hi < D(".04055")
    assert 0 < slope.lo and slope.hi < D(".024")
    print("Uniform map on", len(images), "cells. Image", image, "Derivative", slope)


def sweep(a, b, mode):
    pending = list(cover(D(a), D(b), D(".02")))
    out = []
    while pending:
        box = pending.pop()
        z = fixed(box, 2)
        d = derivatives(box, z, mode == 0)
        if mode == 0:
            d = d[1]
        if d.lo > 0 if mode > 0 else d.hi < 0:
            out.append(d)
            continue
        mid = (box.lo + box.hi) / 2
        assert box.hi - box.lo > D("1e-8"), (box, z, d)
        pending.extend([I(box.lo, mid), I(mid, box.hi)])
    bound = hull(out)
    print("x from", a, "to", b, "order", 2 if mode == 0 else 1, "on", len(out), "cells:", bound)
    return bound


def peak():
    low = D(".1878877251340106892031278111623")
    h = D(".1878877251340106892031278111625")
    for x, sign in [(I(low), 1), (I(h), -1)]:
        z = fixed(x, 28)
        ds = derivatives(x, z)
        print("x =", x.lo, "slope", ds)
        assert ds.sign() == sign
    box = I(low, h)
    z = fixed(box, 28)
    val = score(box, z)
    assert D(".99795416695418331804972925") < val.lo and val.hi < D(".99795416695418331804972926")
    print("Peak z", z.lo, z.hi)
    print("Peak C", val.lo, val.hi)
    return box, z, val


def certify():
    with localcontext() as ctx:
        ctx.prec = PRECISION
        rough_bounds()
        precheck()
        assert sweep(".10", ".18", 1).lo > D(".0001109")
        assert sweep(".18", ".20", 0).hi < D("-.02980")
        assert sweep(".20", ".54", -1).hi < D("-.00001028")
        return peak()


if __name__ == "__main__":
    certify()
