"""Cross-check notes 17, 20 and 29 in independent coordinate systems."""

import io
import unittest
from contextlib import redirect_stdout
from decimal import Decimal as D
from decimal import getcontext, localcontext

from . import boundary_d, local_peak, screen_d
from .peak_intervals import PRECISION, I, variables


class BoundaryTests(unittest.TestCase):
    def test_integer_cover(self):
        counts = screen_d.certify()
        self.assertEqual(len(counts), 13)
        self.assertEqual(sum(counts.values()), 43351)
        self.assertTrue(all(v > 0 and v % 2 == 1 for v in counts.values()))

    def test_slack_coordinates(self):
        old = getcontext().prec
        signs = boundary_d.certify()
        self.assertEqual(getcontext().prec, old)
        self.assertEqual(len(signs), 13)
        for label, x in signs.items():
            self.assertLess(x.hi, 0, label)

    def test_fourteen_equalities(self):
        # Obtain the optimum only from the earlier Newton system, then
        # reconstruct both short edges and the objective in note 29.
        with localcontext() as ctx, redirect_stdout(io.StringIO()):
            ctx.prec = PRECISION
            point, _ = local_peak.root()
            x, z, k = point
            _, _, old, chart = local_peak.reduced(point)
            a = b = c = I(1)
            y = 1 - x * x / 2
            sn = (1 - y * y).sqrt()
            p = 1 - z
            u = 1 / (1 + chart[6])
            v = I(".96")
            q = I(".98")
            short = I(".02")
            ratio = p + k * z
            data = [p, ratio, a, b, short, short, short, I(0), short, u]
            ru, slack = boundary_d.edge_functions(*variables(data), y, q, v)
            H = boundary_d.angular(u, v, c, I(".5"), I(".5"), y)
            theta = (sn / (ratio - y)).atan()
            height = (1 - 1 / (2 * (1 + y))).sqrt()
            for err in (
                ru.v - short,
                slack.v,
                H / (H + 2 * theta) - old,
                u * v * sn * height - I(".06"),
            ):
                self.assertLessEqual(err.lo, 0)
                self.assertGreaterEqual(err.hi, 0)
                self.assertLess(err.hi - err.lo, D("1e-23"))


if __name__ == "__main__":
    unittest.main()
