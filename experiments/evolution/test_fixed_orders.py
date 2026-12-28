"""Reproduce the sharp volume coefficient in note 35."""

import unittest
from decimal import Decimal as D
from decimal import localcontext
from fractions import Fraction as Q

from . import check_fixed_orders as fixed


class FixedVolumeLimitTests(unittest.TestCase):
    def test_full_certificate(self):
        boxes, bound = fixed.certify()
        self.assertEqual(boxes, ((16, 5), (3, 2), (4, 3), (354, 11)))
        self.assertLess(bound.hi - bound.lo, D("1e-18"))
        self.assertTrue(bound.lo <= D("40.013437726401983504708497") <= bound.hi)

    def test_join_of_diameter_branches(self):
        with localcontext() as ctx:
            ctx.prec = fixed.PRECISION
            for value in (".38", ".49", ".5", ".55", ".62"):
                with self.subTest(p=value):
                    p = fixed.I(value)
                    z = fixed.I(".58")
                    root = (1 - p * (1 - p)).sqrt()
                    q = fixed.RHO / root
                    h = fixed.I(abs(1 - 2 * D(value))) / (2 * root)
                    first = fixed.inside(p, q, z)
                    side = 1 if D(value) <= D(".5") else 2
                    other = fixed.outside(p, h, z, side)
                    self.assertLessEqual(
                        max(first.lo, other.lo), min(first.hi, other.hi)
                    )
                    a, b = (1 + p) / (2 * root), (2 - p) / (2 * root)
                    ab2 = (a - b) * (a - b) + q * q
                    self.assertTrue(ab2.lo <= 1 <= ab2.hi)

    def test_positive_height(self):
        lo, hi = fixed.strict_witness()
        self.assertTrue(Q("40.01343774119") < lo <= hi < Q("40.01343774120"))

    def test_unknown_certificate_stage(self):
        with self.assertRaisesRegex(ValueError, "unknown test"):
            fixed.passes(4, ())


if __name__ == "__main__":
    unittest.main()
