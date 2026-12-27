"""Exact two-variable certificate for the fixed thresholds in docs/24-curvature-bound.md.

No input files, floating-point operations or numerical optimizers are used.
Run with standard Python, for example python -B -m experiments.evolution.slices_bound.
"""

from collections import Counter
from fractions import Fraction as Q

EDGE = Q(1, 50)
SIX_VOLUMES = Q(3, 50)
TARGET = Q(4)
MAX_DEPTH = 48


def lower_bound(a, b, c, d):
    """Cover [a,b] x [c,d] in (lambda, W). Return None to subdivide."""
    if c >= TARGET:
        return "W"
    # Upper bounds on T, t, alpha*beta.
    T = d / a
    t = EDGE * T
    if not (0 < T and t < Q(1, 2)):
        return None
    z = max(4 * EDGE**2, (1 - EDGE - 1 / T) / (1 - EDGE), 4 * T / 27)
    if z >= 1 or b * z >= 1:
        return None

    # Both terms are increasing functions of the unknown width.
    denom = b - 2 * b * z + z
    if denom <= 0:
        return None
    s = min((1 - b * z) / denom, (1 / b - t) / (1 - t))
    if not 0 < s <= 1:
        return None

    # Two independent lower bounds on the area of triangle 1.
    x = a * s
    q = (1 + 4 * (b * SIX_VOLUMES) ** 2) / 3 if b * SIX_VOLUMES <= Q(1, 5) else Q(1)
    first = max(3 * x * x / (1 + (SIX_VOLUMES * x) ** 2), a * a * s / (1 - (1 - q) * s))
    if c + first >= TARGET:
        return "triangle 1"

    # Upper bound on |M|/(1+f(v)). AP controls large T and ED small T.
    r = (1 / EDGE - 1) / s
    if T < 1:
        r = min(r, max(t / s, T / (1 - T)))
    rest = a * a * (1 - 2 * t + s * (1 - t)) / (1 + t + r)
    if c + first + rest >= TARGET:
        return "three triangles"
    return None


def certify():
    stack = [(Q(1), Q(17), Q(0), TARGET, 0)]
    counts = Counter()
    deepest = 0
    area = Q(0)
    while stack:
        a, b, c, d, depth = stack.pop()
        result = lower_bound(a, b, c, d)
        if result is not None:
            counts[result] += 1
            deepest = max(deepest, depth)
            area += (b - a) * (d - c)
            continue
        if depth >= MAX_DEPTH:
            raise ArithmeticError(f"unresolved box {(a, b, c, d)}")
        if 2 * (b - a) > d - c:
            mid = (a + b) / 2
            stack.extend(((a, mid, c, d, depth + 1), (mid, b, c, d, depth + 1)))
        else:
            mid = (c + d) / 2
            stack.extend(((a, b, c, mid, depth + 1), (a, b, mid, d, depth + 1)))
    if area != 16 * TARGET:
        raise ArithmeticError("incorrect total area")
    return counts, deepest, area


if __name__ == "__main__":
    counts, depth, area = certify()
    print("Certified multiplier:", TARGET)
    print("Boxes:", sum(counts.values()), dict(counts))
    print("Maximum subdivision depth:", depth)
    print("Covered rectangle area:", area)
