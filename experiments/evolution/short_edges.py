"""Exact checks for the short-edge family in docs/14-curvature-thresholds.md.

Only the displayed summaries use floating point. The sign certificate covers
the whole interval, while the independent surface verifier runs on samples.
"""

from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import comb, sqrt

from experiments.surfaces.verify import (
    MODELS,
    cross,
    dot,
    load,
    pairs,
    require,
    sub,
    verify,
)

from .concentration import HULL, concentration, square

LAST = Q(1, 10)
CORNERS = ((1, 1, 0), (1, 0, 1), (0, 1, 1), (0, 0, 0))


def rows(t):
    """Homogeneous barycentric numerators, degree at most three."""
    z = {v: tuple(int(i == j) for j in range(4)) for i, v in enumerate(HULL)}
    z.update(
        {
            "012": (1 + t, 0, t, 1),
            "023": (1, 0, t - t * t, 1),
            "034": (t, 1 - 2 * t, t * t * (1 - t), 1 - t),
            "045": (0, 2, t * t, 1),
            "056": (0, 4, 3 * t * t, 1),
            "016": (t * (1 - 3 * t), 4 + 8 * t, 5 * t * t, 5 * t),
            "135": (0, 1, t, 1),
            "136": (4 - 3 * t, 4, t * (8 - 3 * t), 8 - 3 * t),
            "246": (t, 0, 2 * t * t, 2),
            "346": (t, 8 - 4 * t, t * t * (8 - 3 * t), 8 - 3 * t),
        }
    )
    return z


def forms(t):
    return (
        (t, t * t, -1, -t * t),
        (0, 0, 1, -t),
        (0, 1, 0, 0),
        (-1, -1, 0, 1),
        (0, 0, 1, -t * t),
        (1, 0, 0, 0),
        (-8 * t, -3 * t * t, 4, 0),
    )


def points(t):
    require(isinstance(t, Q) and 0 <= t <= LAST, "expected rational 0 <= t <= 1/10")
    return {
        v: tuple(Q(dot(row, col), sum(row)) for col in zip(*CORNERS)) for v, row in rows(t).items()
    }


def fixed_sign(values):
    """Polynomial sampled at 0,...,5. Recover power coefficients by differences."""
    require(len(values) == 6, "degree bound")
    p, basis = [Q(0)] * 6, [Q(1)]
    for k in range(6):
        for j, b in enumerate(basis):
            p[j] += values[0] * b
        # binomial(t, k+1) = binomial(t, k) * (t-k)/(k+1)
        basis = [(a - k * b) / (k + 1) for a, b in zip([0] + basis, basis + [0])]
        values = [b - a for a, b in pairwise(values)]
    while p and p[0] == 0:
        p.pop(0)
    if not p:
        return 0
    require(abs(p[0]) > sum(abs(c) * LAST**j for j, c in enumerate(p[1:], 1)), "uncertified sign")
    return 1 if p[0] > 0 else -1


def check_signs():
    labels = set(load(MODELS / "szilassi.json")["vertices"])
    require(labels == set(rows(0)), "labels")
    for v in labels:
        for i in range(7):
            values = [dot(rows(t)[v], forms(t)[i]) for t in range(6)]
            require((fixed_sign(values) == 0) == (str(i) in v), "incidence")
    groups = list(combinations("0123456", 4))
    require(
        len(groups) == comb(7, 4)
        and all(any(set(v) <= set(group) for v in labels) for group in groups),
        "quadruple coverage",
    )


def check_limit():
    faces = verify(load(MODELS / "szilassi.json"), mode="strict")["faces"]
    p = points(Q(0))
    collapsed = {tuple(sorted((i, j))) for f in faces.values() for i, j in pairs(f) if p[i] == p[j]}
    require(collapsed == {("012", "023"), ("034", "346"), ("246", "256")}, "collapsed edges")
    four_areas_squared = []
    volume6 = 0
    for i in range(7):
        f = faces[str(i)]
        av = tuple(map(sum, zip(*(cross(p[v], p[w]) for v, w in pairs(f)))))
        four_areas_squared.append(square(av))
        volume6 += dot(p[f[0]], av)
    require(
        four_areas_squared == [Q(x, 64) for x in (12, 75, 48, 44, 192, 48, 3)], "limiting areas"
    )
    require(abs(volume6) == Q(1, 2), "limiting volume")
    return four_areas_squared, abs(volume6) / 6


def joint_points(t, h):
    """Two independent parameters from section 4.2, including the limit."""
    require(
        all(isinstance(x, Q) and 0 <= x <= LAST for x in (t, h)),
        "expected two rational parameters in [0,1/10]",
    )
    w = t * t * h * h
    corners = ((1, 0, 0), (Q(3, 4), h, 0), (0, 0, 1), (0, 0, 0))
    result = dict(zip(HULL, corners))
    a_u = t / (1 - 2 * t)
    a_x = (4 - 3 * t) / (16 - 6 * t)
    a_y = t / (16 - 6 * t)
    a_t = (1 - 3 * t) / 13
    weights = {
        "012": (1 + t, 0, w, 1),
        "023": (1, 0, w * (1 - 2 * t), 2),
        "045": (0, 2, t * w, 1),
        "056": (0, 4, 3 * w * t, 1),
        "246": (t / 4, 0, w * t, 1),
        "135": (0, 1, w, 1),
        "034": (a_u, 1 - 2 * a_u, t * w, 1),
        "136": (a_x, 1 - 2 * a_x, w, 1),
        "346": (a_y, 1 - 2 * a_y, t * w, 1),
        "016": (t * a_t, 1 + t - a_t, w * t, t),
    }
    for label, row in weights.items():
        result[label] = tuple(Q(dot(row, col), sum(row)) for col in zip(*corners))
    return result


def sample(t, h=None):
    require(t > 0 and (h is None or h > 0), "the limit is not a strict model")
    p = points(t) if h is None else joint_points(t, h)
    faces = load(MODELS / "szilassi.json")["faces"]
    (lo, hi), volume = concentration(p, faces)
    require(max(square(sub(p[i], p[j])) for i, j in combinations(p, 2)) == 2, "diameter")
    length2 = min(square(sub(p[v], p[w])) for f in faces.values() for v, w in pairs(f))
    area2 = min(
        square(tuple(map(sum, zip(*(cross(p[v], p[w]) for v, w in pairs(f)))))) / 4
        for f in faces.values()
    )
    if h is None:
        require(volume**2 > Q(8, 10000) and area2 > Q(4, 10000), "volume or area")
    return lo, hi, length2 / 2, area2 / 4, volume**2 / 8


if __name__ == "__main__":
    check_signs()
    print("4 A_i^2 and volume at t=0:", check_limit())
    for i in range(1, 5):
        t = Q(1, 10**i)
        lo, hi, e2, a2, v2 = sample(t)
        print(t, "C", float(lo), float(hi), "l/L, A/L^2, V/L^3", sqrt(e2), sqrt(a2), sqrt(v2))
        lo, hi, e2, a2, v2 = sample(t, t)
        print(
            "joint",
            t,
            "gap/(th), e/t, v/h",
            float((1 - lo) / t**2),
            sqrt(e2) / float(t),
            sqrt(v2) / float(t),
        )
