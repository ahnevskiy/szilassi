"""Independent arithmetic and coverage checks for the projection in note 37."""

import unittest
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from itertools import pairwise
from unittest.mock import patch

from . import check_near as proof
from .peak_intervals import PRECISION, I

N = proof.N


class ProjectionTest(unittest.TestCase):
    def test_cells(self):
        for (sides, cuts), expected in zip(proof.STRIPS, (32, 40), strict=True):
            count = 0
            for left, right in pairwise(sides):
                for lam, top in pairwise(cuts):
                    count += 1
                    s, S, delta, T, Z, prod, volume, rmin = (
                        Q(k, N) for k in proof.cell(lam, top, left, right)
                    )
                    self.assertEqual((s, S, rmin), (Q(left, 1000), Q(right, 1000), 20))
                    low, high = Q(lam, 10), Q(top, 10)
                    self.assertEqual(delta, Q(".06") * low)
                    t = Q(".374") / low
                    self.assertGreaterEqual(T, t)
                    self.assertGreaterEqual(Z, t / 20)
                    j = Q(".06") * (1 - high * (S + t * t / 20)) / (1 - S)
                    self.assertTrue(0 < volume <= j)
                    p = j / (Q(".06") * high)
                    m = 1 / high
                    if m > S + (1 - S) * t:
                        p = max(p, (m - S) / (1 - 2 * S + S * m))
                    self.assertTrue(0 < prod <= p)
            self.assertEqual(count, expected)

    def test_arcsine(self):
        # Independent decimal intervals for atan(x/sqrt(1-x*x)).
        with localcontext() as ctx:
            ctx.prec = PRECISION
            for k in (0, 1, N // 5, proof.RT // 2, proof.RT3 // 2, N - 1, N):
                x = I(Decimal(k) / N)
                angle = (x / (1 - x * x).sqrt()).atan() if k < N else 2 * I(1).atan()
                self.assertLessEqual(Decimal(proof.asin_lower(k)) / N, angle.lo)
                self.assertGreaterEqual(Decimal(proof.asin_upper(k)) / N, angle.hi)

    def test_both_strips(self):
        # Run one complete rectangle from each strip, including both signs.
        self.assertEqual(proof.cover(proof.cell(140, 150, 5, 10)), (1194, 18))
        self.assertEqual(proof.cover(proof.cell(10, 15, 80, 100)), (2591, 17))

    def test_unresolved_is_failure(self):
        with (
            patch.object(proof, "rejection", return_value=0),
            self.assertRaises(ArithmeticError),
        ):
            proof.cover(proof.cell(10, 15, 5, 10))


if __name__ == "__main__":
    unittest.main()
