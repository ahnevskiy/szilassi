"""Exact interval, limiting sizes and angle checks for the short-edge family."""

import math
import unittest
from fractions import Fraction as Q

from . import short_edges as se


class ShortEdgeTests(unittest.TestCase):
    def test_interpolation(self):
        for power in range(6):
            self.assertEqual(se.fixed_sign([-(i**power) for i in range(6)]), -1)
        self.assertEqual(se.fixed_sign([0] * 6), 0)
        with self.assertRaisesRegex(ValueError, "uncertified sign"):
            se.fixed_sign([i * (1 - 10 * i) for i in range(6)])

    def test_signs_and_limit(self):
        se.check_signs()
        areas4, volume = se.check_limit()
        self.assertEqual(min(areas4), Q(3, 64))
        self.assertEqual(volume, Q(1, 12))
        with self.assertRaises(ValueError):
            se.sample(Q(0))

    def test_short_edges(self):
        prev = 0
        for n in (10, 100, 1000, 10000):
            lo, hi, e2, a2, v2 = se.sample(Q(1, n))
            self.assertTrue(prev < lo <= hi < 1)
            self.assertGreater(min(a2, v2), Q(1, 10000))
            self.assertAlmostEqual(math.sqrt(e2) * n, 0.25, delta=0.25 / n)
            prev = hi
        slope = 11 / (math.sqrt(3) * (16 * math.pi / 3 - math.acos(5 / 6)))
        self.assertAlmostEqual(float(n * (1 - lo)), slope, delta=0.5 / n)

    def test_joint_limit(self):
        z = se.joint_points(Q(0), Q(0))
        self.assertEqual(z["034"], z["346"])
        self.assertEqual(z["246"], z["256"])
        for i, j in ((3, 3), (3, 5), (5, 3)):
            t, h = Q(1, 10**i), Q(1, 10**j)
            lo, hi, e2, _, v2 = se.sample(t, h)
            self.assertTrue(1 - t * h < lo <= hi < 1)
            self.assertTrue(e2 > (t / 30) ** 2 and v2 > (h / 110) ** 2)
            self.assertAlmostEqual(
                math.sqrt(e2) / float(t), 15 / (256 * math.sqrt(2)), delta=0.0002
            )
            self.assertAlmostEqual(math.sqrt(v2) / float(h), 1 / (72 * math.sqrt(2)), delta=1e-8)


if __name__ == "__main__":
    unittest.main()
