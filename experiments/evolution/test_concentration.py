"""Regression checks for the two bounds and the unconstrained family."""

import math
import unittest
from fractions import Fraction as Q

from .concentration import (
    CANDIDATE, PI_HI, PI_LO, angle, candidate, stretch, upper_bound,
)


class TestConcentration(unittest.TestCase):
    def test_candidate(self):
        (lo, hi), ratios = candidate()
        self.assertLess(Q("0.99527676128"), lo)
        self.assertLessEqual(lo, hi)
        self.assertLess(hi, Q("0.99527676129"))
        for square, threshold in zip(ratios, (Q(1, 50), Q(1, 100), Q(1, 100))):
            self.assertGreater(square, threshold**2)
        self.assertEqual(candidate(tuple(tuple(-3*x for x in p) for p in CANDIDATE)),
                         ((lo, hi), ratios))

    def test_collapsed_planes(self):
        with self.assertRaisesRegex(ValueError, "dependent normals"):
            candidate((CANDIDATE[1],) + CANDIDATE[1:])

    def test_angles(self):
        for k, x in enumerate((1, 0, -1), start=1):
            lo, hi = angle((1, 0, 0), (x, 1, 0))
            self.assertLessEqual(lo, k*PI_HI/4)
            self.assertGreaterEqual(hi, k*PI_LO/4)
            self.assertLessEqual(lo, hi)
            self.assertLess(hi-lo, Q(1, 10**15))
        with self.assertRaisesRegex(ValueError, "collinear edges"):
            angle((1, 0, 0), (-1, 0, 0))

    def test_upper_bound(self):
        upper = upper_bound(Q(1, 50), Q(1, 100))
        self.assertLess(Q("0.9999978379"), upper)
        self.assertLess(upper, Q("0.999997838"))
        self.assertEqual(upper_bound(Q(0), Q(1, 100)), 1)
        self.assertEqual(upper_bound(Q(1, 50), Q(0)), 1)

    def test_stretch_asymptotic(self):
        predicted = (6*math.sqrt(3) + 2*math.sqrt(22) - 2)/(4*math.pi)
        prev = 0
        for t in (1, 100, 1000, 100000):
            lo, hi = stretch(t)
            self.assertTrue(prev < lo <= hi < 1)
            prev = hi
            if t >= 100:
                self.assertAlmostEqual(float(t*(1-lo)), predicted, delta=1.1/t)


if __name__ == "__main__":
    unittest.main()
