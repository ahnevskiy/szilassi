"""Strict witnesses for the volume limit and its scaled angular projection."""

import unittest
from fractions import Fraction as Q

from . import check_flat_orders as flat


class FlatOrderTests(unittest.TestCase):
    def test_constants(self):
        bounds = (*flat.flat_lower_bounds(), flat.limit())
        for (lo, hi), digits in zip(
            bounds, (3572611242333, 3789473790622, 4044128280873)
        ):
            self.assertTrue(Q(digits, 10**11) < lo <= hi < Q(digits + 1, 10**11))
            self.assertLess(hi - lo, Q(1, 10**13))

    def test_fixed_limits(self):
        lo, hi = flat.limit()
        for power in (3, 5):
            with self.subTest(power=power):
                t = Q(1, 10**power)
                gap, projected = flat.sample(t)
                self.assertTrue(hi < gap[0] <= gap[1] < lo + 72 * t)
                self.assertTrue(
                    gap[1] < projected[0] <= projected[1] < gap[0] + 4 * t**2
                )

    def test_joint_limits(self):
        free = flat.flat_lower_bounds()[0]
        previous = Q(50)
        for power in (1, 2, 3):
            with self.subTest(power=power):
                zeta = Q(1, 10**power)
                t = zeta**6
                lo, hi = flat.limit(zeta)
                gap, projected = flat.sample(t, zeta)
                self.assertTrue(free[1] < lo <= hi < previous)
                self.assertTrue(hi < gap[0] <= gap[1] < lo + 100 * t)
                self.assertTrue(
                    gap[1] < projected[0] <= projected[1] < gap[0] + 5 * t**2
                )
                previous = lo
        self.assertTrue(Q("35.79588") < gap[0] <= gap[1] < Q("35.79589"))

    def test_height_and_plane_domain(self):
        with self.assertRaisesRegex(ValueError, "positive height"):
            flat.sample(Q(0))
        with self.assertRaisesRegex(ValueError, "zeta"):
            flat.planes(Q(0))


if __name__ == "__main__":
    unittest.main()
