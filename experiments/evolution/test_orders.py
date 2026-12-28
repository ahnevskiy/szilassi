"""Regression checks for the three-threshold asymptotics in note 26."""

import unittest
from fractions import Fraction as Q

from . import check_orders as orders


class OrderTests(unittest.TestCase):
    def test_limit_polygons(self):
        self.assertEqual(min(orders.joint_areas()), Q(1, 56))
        for sign in (-1, 1):
            orders.check_endpoint(sign)

    def test_strict_families(self):
        for sign in (-1, 1):
            for scale in (1, 10):
                with self.subTest(sign=sign, scale=scale):
                    lo, hi = orders.sample(sign, scale)
                    self.assertTrue(0 < lo <= hi)

    def test_near_optimal(self):
        lo, hi = orders.near_optimal_sample()
        self.assertTrue(Q("8.9254") < lo <= hi < Q("8.9262"))

    def test_constant_intervals(self):
        ranges = orders.constants()
        for (lo, hi), digits in zip(
            ranges, (8925418375033, 5111928049733, 424413181578)
        ):
            self.assertTrue(Q(digits, 10**12) < lo <= hi < Q(digits + 1, 10**12))
            self.assertLess(hi - lo, Q(1, 10**14))

    def test_area_branch(self):
        ranges = orders.area_branch()
        for (lo, hi), digits in zip(
            ranges, (5690954563113, 1033291149618, 5827347369374)
        ):
            self.assertTrue(Q(digits, 10**11) < lo <= hi < Q(digits + 1, 10**11))
            self.assertLess(hi - lo, Q(1, 10**12))

    def test_avoid_degenerate_parameters(self):
        with self.assertRaisesRegex(ValueError, "positive parameters"):
            orders.coordinates(Q(1, 1000), Q(0))


if __name__ == "__main__":
    unittest.main()
