"""Check the interfaces of the two covers for the last strip."""

import unittest
from fractions import Fraction
from itertools import pairwise
from unittest.mock import patch

from . import check_middle as cert
from . import separation

N = cert.N


class MiddleTest(unittest.TestCase):
    def test_distance_to_plane(self):
        # Note 39. Round the logarithm bound up by log(1+x) <= x.
        threshold = Fraction(separation.CUTOFF, 10**12)
        lower = Fraction("0.99795416695418331804972925")
        upper = Fraction("0.99795416695418331804972926")
        self.assertLess(threshold, lower)
        self.assertLess(lower, upper)
        bound = 2 * (upper - threshold) / (threshold * (1 - upper))
        self.assertLess(bound, Fraction(1796, 10**13))
        self.assertLess(Fraction(1007, 1000) * bound, Fraction(181, 10**12))

    def test_complement(self):
        cert.check_join()
        n = Fraction(1, 21)
        self.assertLessEqual(Fraction(cert.N_MIN, N), n)
        self.assertGreater(Fraction(cert.N_MIN + 1, N), n)
        for left, right in pairwise(cert.CUTS):
            rows = list(cert.domains(left, right))
            for lo, hi in rows:
                self.assertEqual(
                    lo[1:5], (0, 6 * N // 100, 6 * N // 100, left * N // 1000)
                )
                self.assertEqual(hi[1:], (3 * N // 8, N, N, right * N // 1000, N))
            limits = [(lo[0], hi[0], lo[-1]) for lo, hi in rows]
            expected = (
                [(N, 15 * N, cert.N_MIN)]
                if right <= 25
                else [(N, 7 * N, cert.N_MIN), (7 * N, 15 * N, 0)]
            )
            self.assertEqual(limits, expected)

    def test_reject_gaps(self):
        with (
            patch.object(cert, "N_MIN", N // 21 + 1),
            self.assertRaises(AssertionError),
        ):
            cert.check_join()
        with (
            patch.object(cert, "CUTS", (5, 26, 100)),
            self.assertRaises(AssertionError),
        ):
            cert.check_join()
        with (
            patch.object(cert.check_near, "R_MIN", 21),
            self.assertRaises(AssertionError),
        ):
            cert.check_join()

    def test_new_bounds(self):
        # Actual leaves from the first slab. Note 34 still needs to split them.
        for code, lo, hi in [
            (
                2,
                (100000000, 30468750, 6000000, 53000000, 500000, 4761904),
                (187500000, 32812500, 29500000, 100000000, 2500000, 100000000),
            ),
            (
                3,
                (100000000, 32812500, 6000000, 53000000, 500000, 4761904),
                (187500000, 35156250, 29500000, 100000000, 2500000, 100000000),
            ),
            (
                4,
                (1150000000, 1171875, 88250000, 76500000, 500000, 4761904),
                (1500000000, 1757812, 100000000, 88250000, 2500000, 52380952),
            ),
        ]:
            self.assertEqual(separation.exclude(lo, hi), 0)
            self.assertEqual(cert.exclude(lo, hi), code)

    def test_unresolved_is_failure(self):
        lo, hi = next(cert.domains(5, 25))
        self.assertEqual(cert.exclude(lo, hi), 0)
        with (
            patch.object(cert, "exclude", return_value=0),
            self.assertRaises(ArithmeticError),
        ):
            cert.cover(5, 25)


if __name__ == "__main__":
    unittest.main()
