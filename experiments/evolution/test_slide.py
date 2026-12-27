"""Exact examples for the two directions of the parallel displacement in §25."""

import unittest
from fractions import Fraction as Q
from itertools import product

from .check_angles import LABEL
from .check_limits import cross, dot, faces, pairs, sub, volume
from .check_slices import EDGES, prepare, solve_rows, square


def shift(params, step, tilt=0):
    k, g, d, u, v, ell, m, i, j = params
    rows = (
        (1 + step, k + step, -g + step, -d + step),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-ell - tilt, -m, 0, 1),
        (0, 0, -v, 1 - v),
        (1, 0, 0, 0),
        (-i, -j, 1, 0),
    )
    return {label: w[:3] for label, w in solve_rows(rows).items()}


def measurements(pts):
    result = {"V": volume(pts)}
    for f, cycle in faces.items():
        area = tuple(map(sum, zip(*(cross(pts[a], pts[b]) for a, b in pairs(cycle)))))
        result[f] = square(area) / 4
    for name in (
        "PR",
        "QS",
        "PT",
        "UQ",
        "RC",
        "SD",
        "TX",
        "UY",
        "AP",
        "BQ",
        "RU",
        "ST",
        "GX",
        "EY",
        "XY",
        "AB",
        "CD",
        "AE",
        "ED",
        "BG",
        "CG",
    ):
        a, b = (pts[LABEL[c]] for c in name)
        result[name] = square(sub(a, b))
    return result


class SlideTests(unittest.TestCase):
    def test_move_then_tilt(self):
        for k, (g, d), (u, v) in product(
            (Q(1, 100), Q(1), Q(50)),
            ((Q(1, 200), Q(1, 200)), (Q(1, 9), Q(2)), (Q(100), Q(1, 50))),
            (
                (Q(1, 4), Q(3, 4)),
                (Q(1, 100), Q(99, 100)),
                (Q(49, 100), Q(51, 100)),
                (Q(97, 100), Q(99, 100)),
            ),
        ):
            _, params = prepare(k, g, d, u, v)
            step = Q(1, 10**18)
            before, after, tilted = shift(params, 0), shift(params, step), shift(params, step, step)
            for a, b in EDGES:
                x, y = sub(before[a], before[b]), sub(after[a], after[b])
                self.assertFalse(any(cross(x, y)))
                self.assertGreater(dot(x, y), 0)
            s0, s1, s2 = map(measurements, (before, after, tilted))
            for key in ["PR", "QS", "PT", "UQ", "RC", "SD", "TX", "UY", "3", "6"]:
                self.assertLess(s1[key], s0[key])
            for key in ["AP", "BQ", "RU", "ST", "1", "2", "4", "5", "V"]:
                self.assertGreater(s1[key], s0[key])
            for key in ["GX", "EY", "XY", "AB", "CD", "AE", "ED", "BG", "CG"]:
                self.assertEqual(s1[key], s0[key])
            for key in ["AB", "CD", "AE", "ED", "BG", "CG"]:
                self.assertEqual(s1[key], s2[key])
            self.assertEqual(
                {name for name in LABEL if after[LABEL[name]] != tilted[LABEL[name]]}, set("RUXY")
            )


if __name__ == "__main__":
    unittest.main()
