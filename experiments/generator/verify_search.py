"""Verify the stored successes of a series C search using rational arithmetic.

Run from the repository root with
python -B -m experiments.generator.verify_search path/to/search.json
"""

import argparse
from fractions import Fraction

from experiments.hull.check import reconstruct
from experiments.surfaces.verify import MODELS, load, require, verify

PROFILES = {
    "historical": (17, 25, "1"),
    "standard": (65, 121, "1/5"),
    "high": (257, 257, "3/32"),
}
OUTCOMES = {
    "contour_failed", "singular_triple", "fourth_plane",
    "self_intersection", "extra_contact", "embedded",
}


def integers(row, size):
    return isinstance(row, list) and len(row) == size and all(type(x) is int for x in row)


def check_sample(sample, grid, levels, step, template):
    q, k = sample["contour"], sample["tilts"]
    require(sample["series"] == "C", "expected series C")
    require(isinstance(q, list) and len(q) == 6 and
            all(integers(p, 2) and all(0 <= v < grid for v in p) for p in q),
            "expected six points on the grid")
    require(integers(k, 6) and all(abs(v) <= levels // 2 for v in k), "invalid tilt indices")
    expected = [[0, 0, 1, 0]]
    area = 0
    scale = 6 * step.denominator
    for i, (x, y) in enumerate(q):
        u, v = q[i-1]
        a, b = y - v, u - x
        area += u*y - v*x
        c = step.numerator * k[i] * max(abs(a), abs(b))
        expected.append([scale*a, scale*b, c, scale*(u*y - v*x)])
    require(area > 0, "expected a counterclockwise contour")
    require(sample["planes"] == expected and all(integers(p, 4) for p in sample["planes"]),
            "planes disagree with contour and tilt step")
    result = verify(reconstruct(sample, template), mode="strict")
    require(result["strict"] and result["genus"] == 1 and result["pairCounts"] == {"1": 21},
            "expected a torus with one edge for each of the 21 face pairs")


def check(report):
    name = report["profile"]
    require(name in PROFILES, "unknown profile")
    grid, levels, step = PROFILES[name]
    require(type(report["grid"]) is int and type(report["tiltLevels"]) is int and
            (report["grid"], report["tiltLevels"], report["tiltStep"]) == PROFILES[name],
            "incorrect profile parameters")
    n, counts, solutions = report["attempts"], report["counts"], report["solutions"]
    require(type(n) is int and n > 0, "invalid attempt count")
    require(isinstance(counts, dict) and counts.keys() == OUTCOMES and
            all(type(v) is int and v >= 0 for v in counts.values()) and sum(counts.values()) == n,
            "invalid outcome counts")
    require(isinstance(solutions, list) and len(solutions) == counts["embedded"],
            "incorrect number of solutions")
    template = load(MODELS / "szilassi.json")
    previous = 0
    for sample in solutions:
        index = sample["index"]
        require(type(index) is int and previous < index <= n, "invalid or unordered trial index")
        try:
            check_sample(sample, grid, levels, Fraction(step), template)
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError(f"C:{index}: {error}") from error
        previous = index


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report")
    args = parser.parse_args()
    try:
        data = load(args.report)
        check(data)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))
    print(f"{data['profile']}: verified {len(data['solutions'])} stored solutions")
