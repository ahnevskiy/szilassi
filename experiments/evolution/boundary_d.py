"""Signs of all thirteen partial derivatives for note 29 (boundary D).

The interval box comes from screen_d.py. The independent coordinates for
differentiation are specified explicitly to keep dependent ranges narrow.
"""

from decimal import Decimal, localcontext

from .peak_intervals import PI, PRECISION, I, Jet, variables


def acos(x):
    assert x.v.lo > 0 if isinstance(x, Jet) else x.lo > 0
    return ((1 - x * x).sqrt() / x).atan()


def angular(u, v, c, xi, zeta, y):
    """H and derivatives at fixed y, with u still independent."""
    de = (c * c - 2 * xi * u + u * u).sqrt()
    ds = (c * c - 2 * zeta * v + v * v).sqrt()
    cosine = (c * c - u * xi - v * zeta + u * v * y) / (de * ds)
    return (
        6 * PI
        + acos(y)
        - acos(xi / c)
        - acos(zeta / c)
        - (u * (c * c - xi * xi).sqrt() / (c * c - xi * u)).atan()
        - (v * (c * c - zeta * zeta).sqrt() / (c * c - zeta * v)).atan()
        - acos(cosine)
    )


def edge_functions(p, ratio, a, b, bq, qs, g, sigma, pr, u, y, q, v):
    """Use known ranges of CQ and CS with the derivatives of b-BQ and b-BQ-QS."""
    q = Jet(q, (b - bq).d)
    v = Jet(v, (q - qs).d)
    r = p + pr
    length = (u * u + v * v - 2 * u * v * y).sqrt()
    den = (ratio * q - p) * (1 + qs / bq) * (1 + sigma)
    lk = den / (p * (v - g))
    j = (1 - lk * g) / (lk - ratio / p)
    intercept = a - (a - p) * a * bq / (q * (b * ratio - p) + (a - p) * bq)
    dist = (
        (intercept - r)
        * (1 - 2 * r * j * (1 - y) / ((r + j) * (r + j))).sqrt()
        / (1 + (intercept / q - 1) * (j / (r + j)))
    )
    odds = g * (1 - u / r) / (v - g) - u * pr / (r * den)
    slack = (p - u) / (v * ratio - u) - odds / (1 + odds) - I(".02") / length
    assert lk.v.lo > (ratio / p).v.hi and (lk * g).v.hi < 1
    assert intercept.v.lo > r.v.hi and odds.v.lo > 0
    return dist, slack


def certify(*, pad=0, volume_loss=0):
    """Allow the outward extensions of note 33, retaining exact defaults."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        return _signs(Decimal(pad), Decimal(volume_loss))


def _signs(pad=0, volume_loss=0):
    assert 0 <= pad <= Decimal(".0001") and 0 <= volume_loss <= Decimal(".0005")
    e = Decimal(".02") - pad
    u, v = I(".373", ".4"), I(".959", 1 - 2 * e)
    h = I(".8635", ".8652")
    sn = I(Decimal(".06") - volume_loss, ".06") / (u * v * h)
    y = (1 - sn * sn).sqrt()
    assert y.lo > I(".980").lo and y.hi < I(".984").hi
    y = I(".980", ".984")
    a = I(".999", 1)
    b = I(Decimal(".959") + 2 * e, 1)
    c = I(".998", 1)
    # xi and zeta are projections, not cosines. Each exceeds m(base).
    lower = (I(".998") * I(".998") + I(b.lo) * I(b.lo) - 1) / (2 * I(b.lo))
    assert lower.lo > I(".497").lo
    slope = 1 - lower / b
    assert slope.hi < I(".51").hi
    xi = zeta = I(".497", ".504")
    gap = Decimal(".003") + Decimal(".51") * (1 - b.lo)
    dif = I(-gap, gap)
    total = I(".994", "1.004")
    assert h.lo * h.lo > I(".745").lo and 1 - a.lo * a.lo / 4 < I(".751").hi
    height2 = I(".745", ".751")
    H = angular(*variables([u, v, c, xi, zeta]), y)
    assert H.v.lo > 0
    assert (y + I("975.4") * sn / H.v).lo > I("12.6").lo
    hu, hv, hc, hj, hk = (x / H.v for x in H.d)
    ratio = I("12.6", "13.6")
    sine = (1 - y * y).sqrt()
    theta = (sine / (ratio - y)).atan()
    logr = sine / theta / ((ratio - y) * (ratio - y) + sine * sine)
    p = I(".9593", 1 - 2 * e)
    q = I(Decimal(".959") + e, 1 - e)
    g, sigma = I(e, ".02008"), I(0, ".15")
    pr = I(e, 1 - e - p.lo)
    bq = qs = I(e, 1 - e - v.lo)
    dist, F = edge_functions(
        *variables([p, ratio, a, b, bq, qs, g, sigma, pr, u]), y, q, v
    )

    # Eliminate p using RU, then ratio using the normalized TX slack.
    assert dist.d[0].hi < 0 and F.d[0].lo > 0 and logr.lo > 0
    multiplier = -F.d[0] / dist.d[0]
    f = [x + multiplier * z for x, z in zip(F.d, dist.d)]
    assert f[1].hi < 0
    weight = -logr / f[1]
    da, db, dq, dv, dg, ds, dr, du = (weight * x for x in f[2:])
    du = du + hu

    # At fixed y, replace u by six times the volume. Differentiate the
    # height formula using sum/difference coordinates for the projections.
    sj = total / (2 * (1 + y)) + dif / (2 * (1 - y))
    sk = total / (2 * (1 + y)) - dif / (2 * (1 - y))
    coef = -du * u / height2
    dj = hj - coef * sj
    dk = hk - coef * sk
    dc = (
        hc
        + c * (hj / a + hk / b)
        + coef
        * c
        * (
            1
            - total / (2 * (1 + y)) * (1 / a + 1 / b)
            - dif / (2 * (1 - y)) * (1 / a - 1 / b)
        )
    )
    signs = {
        "TX slack": -weight,
        "RU": -weight * multiplier,
        "CG": dg,
        "sigma": ds,
        "PR": dr,
        "log volume": du * u,
        "1-AD^2": dj / (2 * a),
        "1-BD^2": dk / (2 * b),
        "1-a": -(da + dj * (1 - xi / a)),
        "1-b": -(db + hv - du * u / v + dk * (1 - zeta / b)),
        "1-c": -dc,
        "QS": dv - hv + du * u / v,
        "BQ": dq - hv + du * u / v,
    }
    for key, value in signs.items():
        assert value.hi < 0, (key, value)
    return signs


if __name__ == "__main__":
    for key, value in certify().items():
        print(key, value)
