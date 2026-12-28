"""Independent planar formula for the limiting area of face 0 in note 40."""

import io
import unittest
from contextlib import redirect_stdout
from decimal import getcontext, localcontext

from experiments.surfaces.verify import cross, dot

from . import check_area, local_peak
from .peak_intervals import PRECISION, D, I, variables


def shoelace(x, z, k):
    """Signed area of PRUQST using barycentric B,C coordinates of note 17."""
    e = I(1) / 50
    height = (1 - x * x / 4).sqrt()
    i, j = 8 * x * (3 - x * x).sqrt() - 1, I(1) / 24
    f = 1 / z - 1
    alpha = (49 * k - f) / 1175
    beta = 1176 * alpha
    p = 1 - (f - alpha) * (z - e) / (1 - z + e)

    def coordinates(b, c):
        return b / (1 + b + c), c / (1 + b + c)

    r = (beta / (49 * k) - p) / (49 * alpha - beta / 49)
    ub, uc = coordinates(r, (1 + k * r) / (49 * k))
    r = (f * i - 1) / (k - f * j)
    tb, tc = coordinates(r, i + j * r)
    return (
        x * height * (e + (z - 2 * e) * (tb - ub) + (1 - 2 * e) * tc - (1 - e) * uc) / 2
    )


class CriticalAreaTest(unittest.TestCase):
    def test_planar_formula(self):
        before = getcontext().prec
        with redirect_stdout(io.StringIO()), localcontext() as ctx:
            ctx.prec = PRECISION
            critical, slope, loss = check_area.certify()
            box, _ = local_peak.root()
            args = variables(box)
            f, g, _, _ = local_peak.reduced(args)
            face = shoelace(*args)
            # Implicit derivative from the tangent cross product.
            direction = cross(f.d, g.d)
            rate = dot(face.d, direction) / direction[0]
            self.assertTrue(D(".05455839656311494805956670") < face.v.lo)
            self.assertTrue(face.v.hi < D(".05455839656311494805956671"))
            self.assertTrue(D(".46557") < rate.lo <= rate.hi < D(".46558"))
            self.assertGreater(loss.lo, 0)
            for x, y in [(critical, face.v), (slope, rate)]:
                self.assertLessEqual(max(x.lo, y.lo), min(x.hi, y.hi))
        self.assertEqual(getcontext().prec, before)


if __name__ == "__main__":
    unittest.main()
