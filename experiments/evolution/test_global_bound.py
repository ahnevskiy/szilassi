"""Regression checks on the certificates of notes 31 and 34.

The complete subdivisions are reproduced by running the two modules.
Numerical comparisons here are diagnostics, not the proof of the bounds.
"""

import math
import unittest
from fractions import Fraction as Q

from . import global_bound as g
from . import separation as sep


class BoundTests(unittest.TestCase):
    def test_outward_trigonometric_lines(self):
        for i in range(1001):
            x = i * g.N // 1000
            self.assertLessEqual(g.asin(x) / g.N, math.asin(x / g.N))
            self.assertLessEqual(g.atan(x * 2) / g.N, math.atan(x * 2 / g.N))

    def test_supremum_rounding(self):
        # Recompute independently, without using the scaled rho in g.
        self.assertEqual(Q(g.D0, g.N), Q(3, 50))
        self.assertEqual(Q(g.E, g.N), Q(1, 50))
        self.assertEqual(Q(g.TARGET, g.N), Q(47, 100))
        k = Q(2 * 3, 50**2)
        self.assertLess(Q(13, 9987) ** 2 * Q(3, 4), (Q(47, 100) * k) ** 2)
        c0 = Q(997954166954, 10**12)
        self.assertEqual(Q(sep.CUTOFF, 10**12), c0)
        self.assertLess(((1 - c0) / c0) ** 2 * Q(3, 4), (Q(74, 100) * k) ** 2)

    def test_splits(self):
        for module in (g, sep):
            lo, hi = g.DOMAIN
            if module is sep:
                lo = (*lo[:4], g.N // 10, 0)
                hi = (hi[0], 3 * g.N // 8, *hi[2:])
            self.assertEqual(module.exclude(lo, hi), 0)
            total = module.measure(lo, hi)
            for i, (l, h) in enumerate(zip(lo, hi)):
                m = (l + h) // 2
                left = hi[:i] + (m,) + hi[i + 1 :]
                right = lo[:i] + (m,) + lo[i + 1 :]
                self.assertEqual(
                    module.measure(lo, left) + module.measure(right, hi), total
                )

    def test_first_volume_slice(self):
        # Check the factor (1-s)^3 and enclosure of the critical point
        # against a rational grid. Include an interval close to s=1.
        N = g.N
        for sl, sh in [(10, 15), (35, 50), (70, 71), (96, 99)]:
            s, S = sl * N // 100, sh * N // 100
            T = N // 20
            root = math.isqrt((3 * N + S) ** 2 - 16 * S * N)
            ma = 4 * N * N // (3 * N + S + root + 1)
            mb = g.cd(4 * N * N, 3 * N + S + root)

            def derivative(y, S=S):
                return 2 * N**3 - (3 * N + S) * y * N + 2 * S * y * y

            self.assertGreaterEqual(derivative(ma), 0)
            self.assertLessEqual(derivative(mb), 0)
            self.assertLessEqual(mb, N)
            mass = g.cd(
                4 * (N - s) ** 3 * T * mb * mb * (N - ma),
                (4 * g.E * N - S * T) * (N * N - S * mb) * N * N,
            )
            for q in (Q(s, N), Q(S, N)):
                for i in range(1, 100):
                    b = Q(i, 100)
                    a = min(b, Q(T, g.E) * b * (1 - b))
                    exact = (1 - q) ** 3 * a * b / ((1 - q * a) * (1 - q * b))
                    self.assertLessEqual(exact, Q(mass, N))


if __name__ == "__main__":
    unittest.main()
