"""Independent checks for the local maximum and the two analytic bounds."""

import io
import unittest
from contextlib import redirect_stdout
from decimal import Decimal as D
from decimal import getcontext, localcontext
from fractions import Fraction as Q
from math import isqrt

from . import check_limits, curve, exclude_dr, local_peak, projective, slices_bound
from .concentration import PI_HI, PI_LO
from .peak_intervals import PI, PRECISION, I, solve, variables


class PeakTests(unittest.TestCase):
    def test_strict_family(self):
        (lo, hi), sizes, shift = projective.family()
        self.assertTrue(Q("0.99795416695418234") < lo <= hi < Q("0.99795416695418237"))
        self.assertLess(shift, Q("1.84e-16"))
        for size, limit, factor in zip(sizes, [Q(1, 50), Q(1, 100), Q(1, 100)], [2, 6, 14]):
            self.assertGreater(size, (limit + factor * shift) ** 2)
        (left, right), defects = projective.limit()
        self.assertTrue(Q("0.99795416695418236") < left <= right < Q("0.99795416695418238"))
        self.assertEqual(defects["045"], (0, 0))
        self.assertEqual(sum(lo > 0 for lo, _ in defects.values()), 5)

    def test_certify(self):
        before = getcontext().prec
        with redirect_stdout(io.StringIO()):
            score, multipliers = local_peak.certify()
        self.assertEqual(before, getcontext().prec)
        self.assertTrue(
            D(".99795416695418331804972925")
            < score.lo
            <= score.hi
            < D(".99795416695418331804972926")
        )
        self.assertEqual(len(multipliers), 14)
        self.assertTrue(all(m.lo > 0 for m in multipliers))
        self.assertTrue(D(808) < multipliers[-1].lo <= multipliers[-1].hi < D(809))

    def test_entire_boundary_curve(self):
        before = getcontext().prec
        with redirect_stdout(io.StringIO()):
            x, z, value = curve.certify()
            local, _ = local_peak.certify()
        self.assertEqual(before, getcontext().prec)
        self.assertTrue(D(".18788") < x.lo <= x.hi < D(".18789"))
        self.assertTrue(D(".04009") < z.lo <= z.hi < D(".04010"))
        self.assertLessEqual(max(value.lo, local.lo), min(value.hi, local.hi))

    def test_interval_arithmetic(self):
        self.assertTrue(PI_LO <= Q(PI.lo) < Q(PI.hi) <= PI_HI)
        with localcontext() as ctx:
            ctx.prec = PRECISION
            (x,) = variables(variables([I(1)]))
            y = x.atan()
            self.assertTrue(y.v.v.lo <= PI.lo / 4 <= y.v.v.hi)
            self.assertTrue(y.d[0].v.lo <= D(".5") <= y.d[0].v.hi)
            self.assertTrue(y.d[0].d[0].lo <= D("-.5") <= y.d[0].d[0].hi)
            with self.assertRaises((ArithmeticError, AssertionError)):
                solve([[I(-1, 1)]], [I(1)])
            with self.assertRaises(ZeroDivisionError):
                I(1) / I(-1, 1)

    def test_atan_cache_respects_decimal_precision(self):
        # The flat-family calculation uses 100 digits, the local peak uses 72.
        # Interleaving them must neither widen nor narrow a later enclosure.
        def at(precision):
            with localcontext() as ctx:
                ctx.prec = precision
                y = I(1).atan()
                return y.lo, y.hi

        before = getcontext().prec
        fine, normal, coarse = (at(p) for p in (100, PRECISION, 28))
        self.assertTrue(coarse[0] < normal[0] < fine[0] < fine[1] < normal[1] < coarse[1])
        self.assertEqual((at(PRECISION), at(100), at(28)), (normal, fine, coarse))
        self.assertEqual(getcontext().prec, before)

    def test_universal_bounds(self):
        # Bound sqrt(3) above to round both lower bounds on K_P+K_Q down.
        scale = 10**20
        s = Q(isqrt(3 * scale * scale) + 1, scale)
        self.assertTrue((s - Q(1, scale)) ** 2 < 3 < s * s)
        delta = Q(3, 50)
        gap14 = min(delta**2 / (Q(3, 2) * (s + 1)), 2 * Q(1, 50) * max(Q(2, 100), 2 * delta / s))
        gap16 = Q(3, 625) / s
        gap19 = Q(8, 633) / s
        gap24 = Q(12, 625) / s
        self.assertTrue(0 < gap14 < gap16 < gap19 < gap24)
        for gap, upper in [
            (gap14, "0.99996505"),
            (gap16, "0.99988975"),
            (gap19, "0.99970976"),
            (gap24, "0.99955914"),
        ]:
            self.assertLess(8 * PI_HI / (8 * PI_HI + gap), Q(upper))
        x = Q(3, 25)
        hull = 8 * PI_HI - 4 * (x - x**3 / 3)
        self.assertLess(hull / (hull + gap24), Q("0.99955060"))

    def test_scalar_partition(self):
        counts, depth, area = slices_bound.certify()
        self.assertEqual((counts["triangle 1"], counts["three triangles"]), (305, 459))
        self.assertEqual((depth, area), (25, 64))
        self.assertEqual(slices_bound.TARGET, 4)

    def test_exclude_extra_angles(self):
        with redirect_stdout(io.StringIO()):
            answers = exclude_dr.main()
        self.assertEqual([n for n, _ in answers], [455, 23649])
        for _, value in answers:
            self.assertLess(value, 975 * exclude_dr.N**2)

    def test_boundary_types(self):
        with redirect_stdout(io.StringIO()):
            check_limits.test_limits()


if __name__ == "__main__":
    unittest.main()
