"""Verify the reduction to the D boundary in note 33.

Run from the root with assertions enabled:
    python -B -m experiments.evolution.check_transfer
"""

import itertools
from fractions import Fraction as Q
from random import Random

from . import boundary_d, screen_d
from .check_limits import params, realize, volume
from .exclude_dr import PI_UP, E, N, W

if not __debug__:
    raise RuntimeError("The rational and interval checks require assertions.")

# s is measured in millionths for the last seven sets of covers.
CUTS = (0, 10, 25, 50, 100, 200, 400, 1000)
MIN_EDGE = Q(1, 50)
S_MAX = Q(1, 1000)
CUTOFF = Q("0.997954166954")
KAPPA = CUTOFF / (1 - CUTOFF)


def scaled(x):
    result = Q(x) * N
    assert result.denominator == 1
    return result.numerator


def scalar_bounds():
    """Check all rounded constants with rational inequalities."""
    e = MIN_EDGE
    pi = Q(PI_UP, N)
    root = Q(".867")
    s = Q(".005")
    assert root**2 > Q(3, 4)
    assert 8 * pi / KAPPA < Q(".0516")
    assert Q(".0516") * root / 2 < Q(".0224")

    # First get q>v. This allows z <= p*s/(rho*v-p).
    assert Q(3, 8) * s / (e - s) == Q(".125")
    assert e - 2 * s / Q(".87") > 0
    assert Q(".06") - s - Q(".0224") * Q(".125") == Q(".0522")
    assert Q(".0224") / Q(".0522") < Q(".43")
    assert Q(".43") / Q(".57") < Q(".755")
    assert Q(".06") - s - Q(".0224") * Q(".755") * s > Q(".0549")
    a = Q(".409")
    assert Q(".0224") / Q(".0549") < a
    assert a / (1 - a) < Q(".70")
    assert (1 - Q(".0549")) * (1 + Q(".70") * s / (1 - Q("1.70") * s)) < 1

    # Equation (7) and the threshold for each strip in v.
    assert Q(".0549") / a > Q(".134")
    assert s / ((1 - a) * Q(".134")) < Q(".064")
    assert (1 - Q(".064") ** 2) * Q("1.003") ** 2 > 1
    assert Q("1.003") * a / (1 - a) < Q(".70")
    w = Q("1.6")
    assert (Q(".0258") * a * w + Q(".70") * s) * (w + 1) < Q(".0549")
    assert Q(".0258") + Q("1.003") * s / ((1 - a) * w) < Q(".0312")
    assert (1 - (Q(".70") * s / Q(".0165")) ** 2) * Q("1.025") ** 2 > 1
    assert Q("2.05") * (1 / Q(".0165") + 1 / Q(".0549")) < 162
    assert 162 + 2 * Q("1.003") * KAPPA < 1141
    for v, level in ((".0549", 825), (".4", 861), (".6", 891), (".8", 931)):
        upper = s * (Q(".985") - Q(v)) * (1 + Q(v) / w) * root / ((1 - a) * Q(".0549"))
        assert 2 * KAPPA * (1 - Q(".0312") ** 2 / 2) - 1141 * upper > level

    # Improved cover for v <= .4 at height >= .715.
    assert -1 + 825 * Q(".0549") / (6 * pi * root * Q(".4")) > Q("5.9")
    assert 4 * Q("5.9") / Q("6.9") ** 2 < Q(".715") ** 2
    assert Q(".715") ** 2 / (2 * root * (1 + s / Q(".06"))) > Q(".27")
    assert KAPPA * Q(".27") > 162 * Q(".70")
    assert 3 * pi / KAPPA < Q(".0194")
    assert 2 * KAPPA * (1 - Q(".0194") ** 2 / 2) > Q("975.4")
    # At v >= .8 the four projected lengths admit the stronger bound.
    assert Q(".185") / ((1 - a) * Q(".8")) < Q(".44")
    assert Q(".20") * (1 + Q(".70") * s / (1 - Q("1.70") * s)) < Q(".44")
    assert max(e / Q(".80"), e / ((1 - a) * w)) < Q(".44")

    # First output and next thresholds.
    assert (Q(".0549") / (Q(".22") * Q(".84") * Q(".64"))) ** 2 < 1 - Q(".88") ** 2
    assert Q(".88") + 825 * Q(".0549") / (6 * pi * Q(".65") * Q(".9644") * Q(".91")) > 5
    assert (Q(".855") - Q(".2")) / Q(".145") > Q("4.5")
    assert Q(".145") / (5 * Q(".855") - 1) < Q(".045")
    assert Q("1.003") * Q(".045") < Q(".046")
    assert Q("2.05") * Q(".045") * (1 / Q(".019775") + 1 / Q(".22")) < 6
    assert Q(".64") ** 2 / (2 * root * (1 + s / Q(".06"))) > Q(".21")
    assert KAPPA * (Q(".21") - 2 * Q(".046")) > 6
    assert Q(".16") * (1 + Q(".70") * s / (1 - Q("1.70") * s)) < Q(".18")
    assert Q(".78") / Q("4.5") < Q(".18")
    assert Q(".06") * (1 - Q(".1848") + Q(".045") * Q(3, 8)) / (
        Q(".1848") * (1 - Q(".045") * s)
    ) < Q(".275")

    # Second output and the four broad s intervals.
    assert (Q(".058625") / (Q(".30") * Q(".92") * Q(".78"))) ** 2 < 1 - Q(".96") ** 2
    assert (
        Q(".96")
        + Q("975.4") * Q(".058625") / (6 * pi * Q(".50") * Q(".9618") * Q(".88"))
        > 8
    )
    assert (Q(".9391") - Q(".125")) / Q(".0609") > 13
    assert Q(".0609") / (8 * Q(".9391") - 1) < Q(".0095")
    assert Q(4 * 8, 9**2) < Q(".78") ** 2
    assert Q("2.05") * Q(".0095") * (1 / Q(".0199525") + 1 / Q(".30")) < Q("1.05")
    assert Q(".78") ** 2 / (2 * root * (1 + s / Q(".06"))) > Q(".323")
    assert Q("975.4") * (KAPPA * Q(".323") - Q("1.05")) / (6 * pi) > 8000
    assert e / (Q(".9582") * 13) + Q(".0609") / (1 - Q(".0095") * s) < Q(".065")
    assert e / Q(".9582") < Q(".065")
    assert Q(".70") / 13 < Q(".065")
    assert Q(".06") * (1 - Q(".276") + Q(".0095")) / (
        Q(".276") * (1 - Q(".0095") * s)
    ) < Q(".17")
    assert Q(".941") + 2 * (e - Q(".065") * s) > Q(".9798")
    assert 1 - Q(".9798") ** 2 / 4 < Q(".76")

    # Only the innermost interval reaches the derivative test.
    s = S_MAX
    assert Q(".941") + Q(".019935") > Q(".95953")
    assert Q(".95953") - Q(".125") > 0
    assert (Q(".95953") - Q(".125")) * (1 + Q(".01953") / Q(".04047")) > 1
    assert Q(".941") + 2 * Q(".019935") > Q(".97906")
    assert (Q(".95953") - Q(".125")) / Q(".04047") > 20
    assert 1 / (8 * Q(".97906") * 20) < Q(".007")
    assert Q(4 * 8, 9**2) < Q(".82") ** 2
    assert Q("2.05") * Q(".007") * (1 / Q(".01999") + 1 / Q(".33")) < Q(".8")
    assert Q(".82") ** 2 / (2 * root * (1 + s / Q(".06"))) > Q(".38")
    k = Q(".38") / Q(".0388")
    assert k / (1 + k * s) - Q(".8") / 9 > Q("9.5")
    assert e / (Q(".97906") * 20) + Q(".04047") / (1 - Q(".007") * s) < Q(".045")
    assert e / Q(".97906") < Q(".045")
    assert Q(".67") / 20 < Q(".045")
    assert Q(".06") * (1 - Q(".3102") + Q(".007")) / (
        Q(".3102") * (1 - Q(".007") * s)
    ) < Q(".16")
    assert 1 - Q(".99") ** 2 / 4 < Q(".87") ** 2
    assert 9 * Q("975.4") > 8700
    assert Q(".8635") * Q(".05984") / Q(".06") > Q(".82")
    assert Q(".8652") * Q(".06") / Q(".0599984") < Q(".866")
    # W0 > rho*(v-e) throughout the compact relaxation.
    lo = Q(".019955")
    assert (6 * lo - 1) * Q(".06") + 3 * lo * (Q(".94") - lo) > 0


def preliminary(
    edge,
    six_volume,
    level,
    gmin,
    lower,
    upper,
    amin,
    *,
    v_lo=0,
    v_hi=1,
    h_lo=0,
    h_hi=1,
    discard=False,
):
    """Cover, with optional restrictions on v and the required height."""
    e, w = scaled(edge), scaled(six_volume)
    full = (
        (w, max(w, scaled(v_lo)), max(w, scaled(h_lo))),
        (N - e, min(N - 2 * e, scaled(v_hi)), scaled(h_hi)),
    )
    box = (tuple(map(scaled, lower)), (scaled(upper[0]), N - 2 * e, scaled(upper[1])))
    kw = {"edge": e, "six_volume": w, "level": scaled(level), "gmin": scaled(gmin)}
    counts = [
        screen_d.cover(full, sign=-1, **kw),
        screen_d.cover(full, target=box, **kw),
        screen_d.cover(full, a_cap=scaled(amin), **kw),
    ]
    if discard:
        counts.append(screen_d.cover(box, refined=True, amin=scaled(amin), **kw))
    return counts


def broad():
    bounds = ((".22", ".84", ".64"), (".65", ".91"), ".88")
    cases = (
        (".015", 825, ".0165", 0, ".4", 0, ".715"),
        (".015", "975.4", ".0165", 0, ".4", ".715", 1),
        (".015", 861, ".0179", ".4", ".6", 0, 1),
        (".015", 891, ".0186", ".6", ".8", 0, 1),
        (".0178", 931, ".0193", ".8", 1, 0, 1),
    )
    for e, level, g, v0, v1, h0, h1 in cases:
        yield preliminary(
            e, ".0549", level, g, *bounds, v_lo=v0, v_hi=v1, h_lo=h0, h_hi=h1
        )

    yield preliminary(
        ".0191",
        ".058625",
        "975.4",
        ".019775",
        (".30", ".92", ".78"),
        (".50", ".88"),
        ".96",
    )

    endpoints = (0, 1000, 2000, 3500, 5000)
    for lower, upper in itertools.pairwise(endpoints):
        s0, s1 = Q(lower, 10**6), Q(upper, 10**6)
        yield preliminary(
            MIN_EDGE - Q(".065") * s1,
            Q(".06") - Q(".17") * s1,
            Q("975.4") + 8000 * s0,
            MIN_EDGE - Q(".0095") * s1,
            (".33", ".941", ".82"),
            (".46", ".87"),
            ".99",
            discard=lower > 0,
        )


def narrow(low, high):
    assert 0 <= low < high <= 1000
    upper = Q(high, 10**6)
    e = E - scaled(Q(".045") * upper)
    w = W - scaled(Q(".16") * upper)
    level = screen_d.LEVEL + scaled(8700 * Q(low, 10**6))
    gmin = E - scaled(Q(".007") * upper)

    def widen(box):
        start, (u, _, h) = box
        return start, (u, N - 2 * e, h)

    outer, mid, inner = map(widen, (screen_d.OUTER, screen_d.MID, screen_d.INNER))

    def test(box=inner, amin=".999", **options):
        options.setdefault("gmin", gmin)
        return screen_d.cover(
            box,
            edge=e,
            six_volume=w,
            level=level,
            refined=True,
            amin=scaled(amin),
            **options,
        )

    return (
        test(outer, ".99", a_cap=scaled(".998")),
        test(outer, ".998", target=mid),
        test(mid, ".998", a_cap=scaled(".999")),
        test(mid, target=inner),
        test(c_cap=scaled(".998")),
        test(extra=scaled(".003")),
        test(gmin=scaled(".02008")),
        test(p_cap=scaled(".9593")),
        test(sigma=scaled(".15")),
        test(ratio=scaled("13.6")),
    )


def cost():
    """Bound the first-order cost of decreasing s at fixed slacks."""
    signs = boundary_d.certify(pad=".000045", volume_loss=".00016")
    assert len(signs) == 13 and all(x.hi < 0 for x in signs.values())
    weights = {
        "RU": Q(".045"),
        "PR": Q(".045"),
        "QS": Q(".045"),
        "BQ": Q(".045"),
        "CG": Q(".007"),
        "log volume": Q(".16") / Q(".05984"),
    }
    total = sum(-Q(signs[k].lo) * value for k, value in weights.items())
    caps = {
        "RU": "2.424",
        "PR": "2.317",
        "CG": "20.535",
        "QS": "3.263",
        "BQ": "2.767",
        "log volume": "1.622",
    }
    assert all(-Q(signs[k].lo) < Q(caps[k]) for k in weights)
    assert total < sum(Q(caps[k]) * rate for k, rate in weights.items()) < 5
    return total


def projected_examples():
    """Direct barycentric checks; the examples need not pass the metric thresholds."""
    rng = Random(2026122811)
    frame = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, 0))

    def draw():
        return Q(rng.randrange(1, 100), 100)

    positive = 0
    for case in range(300):
        s = draw() / (200 if case % 2 else 2)
        z = draw() * (s if case % 2 else 1 - s)
        U, V = 1 - z - s, 1 - z
        k, delta = draw(), draw()
        slope = 5 * draw() / s
        gamma = slope + delta
        scale = gamma * (1 - U) + delta * V
        data = (
            U / V,
            z / (1 - U),
            delta * V / scale,
            draw(),
            draw(),
            scale,
            scale / k,
            draw(),
            draw(),
        )
        _, _, _, uu, vv, L, J, I, M = params(data)
        assert uu == U and vv == V
        ell, m = V * L / scale, V * M * k / scale
        i, j = (1 - U) * I / scale, (1 - U) * J * k / scale
        pts = realize(data, frame)

        def project(name, pts=pts, z=z):
            # Unit rays x=B-O and w=A-O, with the old C-D as third axis.
            av, bv, cv = pts[name]
            return bv, av, cv - z * (1 - av - bv)

        fv = gamma * z + delta * V
        fu = fv + s * slope
        t = (k + fv) / (1 + fv)
        ratio = 1 / t
        rs = slope / (1 + fv)
        lam = slope * z / fv
        u, v = V / (V + m), V / (V + ell)
        g, intercept = z / (z + i), z / (z + j)
        p, q = fv / (k + fv), fu / (1 + fu)
        r, _, zs = project("056")
        assert project("045") == (p, 0, 0)
        assert project("012") == (0, q, s * (1 - q))
        assert project("246") == (0, g, 0)
        assert 0 < g < v and 0 < u < intercept < p < r < 1
        assert zs == (r - p) / (ratio * rs)
        assert rs * s == (q - p / ratio) / (1 - q)
        assert 1 / intercept == 1 / r + (1 / p - 1 / r) / lam
        W0 = (ratio * q - p) * (1 - v) / (1 - q)
        assert lam * p * (v - g) / (g * W0) == (V * i - z * ell) / (s * ell) > 1 / U
        a1, b1, z1 = project("034")
        a2, b2, z2 = project("346")
        assert z1 == z2 == 0
        assert a1 / u + b1 / v == a2 / u + b2 / v == 1
        assert b1 / v == (p - u) / (ratio * v - u)
        assert b2 / (v - b2) == g * (1 - u / intercept) / (v - g)
        assert b1 > b2
        at, bt, zt = project("016")
        d = fu / (k + fu)
        assert d == 1 - (1 - p) * (1 - q) / (q * (ratio - p) + (1 - p) * (1 - q))
        m0 = (lam / g - ratio / p) / (1 - lam)
        assert at / d + bt / q == 1 and at == r * (1 + m0 * bt)
        assert zt - zs == (bt + t * (at - r)) / rs
        if m0 >= 0:
            positive += 1
            assert 0 <= zt - zs <= min(s, (1 - r) / rs)
        _, ar, zr = project("023")
        assert s * (1 - q) - zr == (q - ar) / rs
        assert v - ar == (ar - p / ratio) / (rs * (V + ell))
        assert 6 * volume(pts) <= s + U * u * v + z * g * intercept
    assert 0 < positive < 300
    return positive


def main():
    scalar_bounds()
    print("Rational transfers: 300, of which m>=0:", projected_examples())
    counts = []
    for number, row in enumerate(broad(), 1):
        print("Initial stage", number, "nodes", sum(row))
        counts.extend(row)
    for low, high in itertools.pairwise(CUTS):
        row = narrow(low, high)
        counts.extend(row)
        print("s in millionths", low, high, "nodes", sum(row))
    assert len(counts) == 103 and all(x > 0 and x % 2 == 1 for x in counts)
    print("Total covers:", len(counts), "nodes:", sum(counts))
    amount = cost()
    print("Derivative cost less than", Q(amount * 1000 // 1 + 1, 1000))


if __name__ == "__main__":
    main()
