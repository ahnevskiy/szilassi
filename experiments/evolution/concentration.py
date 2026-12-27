"""Certificates for docs/13-curvature-gap.md. Standard library only.

Run python -B -m experiments.evolution.concentration from the repository root.
Fractions are exact. Only the displayed decimal summaries use floating point.
"""

import math
from fractions import Fraction as Q
from itertools import combinations

from experiments.surfaces.verify import (
    MODELS, cross, det, dot, load, pairs, require, sub, verify,
)

# ax + by + cz = d, ordered by face number in scheme A.
CANDIDATE = (
    (-7469894, 1612665, 3906600, 4992),
    (9788145, -329994, -1342231, 146366),
    (8431375, 1652813, -3119320, 477993),
    (4094949, -3255799, -7454706, 681824),
    (-9396961, -20308, 2850906, 316668),
    (-1667263, -8065609, -7267603, 1322023),
    (6776455, -4607387, -6553562, 493948),
)
HULL = ("124", "145", "235", "256")
INNER = ("012", "045")
SCALE = 10**17


def intersect(planes, label):
    rows = [planes[int(f)] for f in label]
    a, b, c = [row[:3] for row in rows]
    w = det(a, b, c)
    require(w != 0, "dependent normals")
    cols = zip(cross(b, c), cross(c, a), cross(a, b))
    return tuple(Q(dot(col, [r[3] for r in rows]), w) for col in cols)


def confirm_hull(points):
    origin, *others = (points[t] for t in HULL)
    a, b, c = (sub(p, origin) for p in others)
    delta = det(a, b, c)
    require(delta != 0, "flat tetrahedron")
    for p in points.values():
        u = sub(p, origin)
        weights = [det(u, b, c)/delta, det(a, u, c)/delta, det(a, b, u)/delta]
        require(min(weights) >= 0 and sum(weights) <= 1, "outside tetrahedron")


def square(v):
    return dot(v, v)


def check_size(points, faces, volume):
    d2 = max(square(sub(p, q)) for p, q in combinations(points.values(), 2))
    ends = [[(points[i], points[j]) for i, j in pairs(f)] for f in faces.values()]
    e2 = min(square(sub(p, q)) for face in ends for p, q in face)
    # Twice the oriented area vector, including concave corners.
    a2 = min(square(tuple(map(sum, zip(*(cross(p, q) for p, q in face)))))
             for face in ends) / 4
    require(2500*e2 >= d2, "short edge")
    require(10000*a2 >= d2**2, "small area")
    require(10000*volume**2 >= d2**3, "small volume")
    return e2/d2, a2/d2**2, volume**2/d2**3


def atan_small(x):
    """Enclose atan(x) between two successive partial sums, |x| <= 1/2."""
    require(abs(x) <= Q(1, 2), "series outside its range")
    power, total = x, Q(0)
    for i in range(30):
        total += power / (2*i+1)
        power *= -x*x
    other = total + power/61
    return min(total, other), max(total, other)


def rounded(lo, hi):
    return Q(math.floor(lo*SCALE), SCALE), Q(math.ceil(hi*SCALE), SCALE)


# Machin's identity.
a0, a1 = atan_small(Q(1, 5))
b0, b1 = atan_small(Q(1, 239))
PI_LO, PI_HI = rounded(16*a0 - 4*b1, 16*a1 - 4*b0)


def atan_unit(x):
    if x <= Q(1, 2):
        return atan_small(x)
    lo, hi = atan_small((x-1)/(x+1))
    return PI_LO/4 + lo, PI_HI/4 + hi


def angle(u, v):
    """Enclose the smaller angle. Reduce atan2 to atan on [0,1]."""
    x = dot(u, v)
    sine2 = square(cross(u, v))
    require(sine2 > 0, "collinear edges")
    a, b = sorted((x*x, sine2))
    z = Q(a, b)
    floor = math.isqrt(z.numerator*SCALE*SCALE // z.denominator)
    lo = atan_unit(Q(floor, SCALE))[0]
    hi = atan_unit(Q(min(floor+1, SCALE), SCALE))[1]
    if x*x < sine2:
        lo, hi = PI_LO/2-hi, PI_HI/2-lo
    if x < 0:
        lo, hi = PI_LO-hi, PI_HI-lo
    return rounded(lo, hi)


def concentration(points, faces):
    model = dict(vertices={i: list(map(str, p)) for i, p in points.items()}, faces=faces)
    report = verify(model, mode="strict")
    require(report["genus"] == 1 and report["saddleSignsExact"], "wrong vertex links")
    require(set(points) - set(report["saddles"]) == set(HULL + INNER), "wrong signs")
    confirm_hull(points)
    bounds = {}
    for i in HULL + INNER:
        rays = [sub(points[j], points[i]) for j in points if len(set(j) & set(i)) == 2]
        require(len(rays) == 3, "wrong incidence")
        angles = [angle(u, v) for u, v in combinations(rays, 2)]
        lo = 2*PI_LO - sum(b for _, b in angles)
        hi = 2*PI_HI - sum(a for a, _ in angles)
        require(lo > 0, "unresolved positive defect")
        bounds[i] = lo, hi
    h0, h1 = (sum(bounds[t][j] for t in HULL) for j in (0, 1))
    i0, i1 = (sum(bounds[t][j] for t in INNER) for j in (0, 1))
    return (h0/(h0+i1), h1/(h1+i0)), Q(report["volume"])


def candidate(planes=CANDIDATE):
    base = load(MODELS / "szilassi.json")
    points = {label: intersect(planes, label) for label in base["vertices"]}
    interval, volume = concentration(points, base["faces"])
    return interval, check_size(points, base["faces"], volume)


def stretch(t):
    base = load(MODELS / "szilassi.json")
    pts = {}
    for k, row in base["vertices"].items():
        x, y, z = map(Q, row)
        shift = (t-1)*(x+y)/2
        pts[k] = (x+shift, y+shift, z)
    return concentration(pts, base["faces"])[0]


def upper_bound(epsilon, nu):
    """Round the upper bound in section 5 outwards on a rational grid."""
    root_lo = Q(math.isqrt(3*SCALE*SCALE), SCALE)
    gap_lo = 16*root_lo*nu**2*epsilon/(1+epsilon)
    return 8*PI_HI/(8*PI_HI + gap_lo)


def main():
    (lo, hi), ratios = candidate()
    require(Q("0.99527676128") < lo <= hi < Q("0.99527676129"), "candidate has changed")
    print("C in (0.99527676128, 0.99527676129)")
    print("l/D, A/D^2, V/D^3:", *(math.sqrt(x) for x in ratios))
    # e = 1/50, nu = 1/100. Compare to the displayed upper bound rationally.
    upper = upper_bound(Q(1, 50), Q(1, 100))
    require(upper < Q("0.999997838"), "rounding of the upper bound")
    print("upper bound:", float(upper))
    for t in (1, 100, 1000, 100000):
        left, right = stretch(t)
        print("stretch", t, "C", float(left), float(right), "t*(1-C)", float(t*(1-left)))
    print("predicted limit:", (6*math.sqrt(3) + 2*math.sqrt(22) - 2)/(4*math.pi))


if __name__ == "__main__":
    main()
