"""Corollary: the same radius-independent certificates work at delta = 1/48.

The argument of note 54 applies with this new delta. Only the two
scalar maxima V change. Do not reuse the original delta-dependent margins.
All 81 choices are verified against the same audited value and norm bounds.
"""

import json
from math import isqrt

from audit_gap import CHECK, HOME, PI1, Q, max_square
from audit_gap import main as original_audit

RADIUS = Q(1, 48)
GRID = 10**14


def ceil_sqrt(x):
    k = isqrt(x.numerator * GRID * GRID // x.denominator) + 1
    assert (k - 1) ** 2 * x.denominator <= x.numerator * GRID**2 < k * k * x.denominator
    return Q(k, GRID)


def main():
    original_audit()  # redo independent checks of value_lo,u,v,ell,h
    rows = {}
    for choice, cert in CHECK["checks"].items():
        val, u, v, l, h = [Q(cert[key]) for key in ("value_lo", "u", "v", "ell", "h")]
        # Analytical maximization for nonnegative u,v in max_square.
        linear2 = max_square(u, v, RADIUS)
        quadratic = PI1**2 * max_square(l, h, RADIUS) / 2
        residual = val - quadratic - Q(72, 10**5)
        assert residual > 0 and residual**2 > linear2
        linear = ceil_sqrt(linear2)
        margin = val - quadratic - linear
        assert margin > Q(72, 10**5)
        rows[choice] = dict(linear_hi=linear, quadratic_hi=quadratic, margin_lo=margin)
    assert len(rows) == 81
    worst = min(rows, key=lambda s: rows[s]["margin_lo"])
    bound = Q(65, 12) + RADIUS
    separation = bound - Q(38, 7)
    assert bound == Q(87, 16) and separation == Q(1, 112)
    result = dict(
        delta=RADIUS, lower=bound, separation=separation, worst=worst, checks=rows
    )
    (HOME / "gap-48.json").write_bytes(
        (json.dumps(result, indent=2, default=str) + "\n").encode()
    )
    print(
        "delta",
        RADIUS,
        "lower",
        bound,
        "separation",
        separation,
        "worst",
        worst,
        "margin",
        float(rows[worst]["margin_lo"]),
    )


if __name__ == "__main__":
    main()
