"""Exact geometric checks plus independent angle checks for the flat limit."""

import math
import unittest
from fractions import Fraction as Q
from itertools import combinations

from experiments.surfaces.verify import MODELS, dot, load, sub

from . import flat


class FlatTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ref = load(MODELS / "szilassi.json")
        cls.data = flat.certificate()

    def test_limit_and_uniform_bounds(self):
        lim = self.data["limit"]
        self.assertEqual(Q(lim["volumeOverT"]), Q(1, 12))
        self.assertEqual(Q(lim["minEdgeSquared"]), Q(1, 144))
        bounds = self.data["uniform"]
        self.assertGreater(Q(bounds["minEdgeOverDLower"]), Q(1, 50))
        self.assertGreater(Q(bounds["minAreaOverD2Lower"]), Q(1, 100))

    def test_limit_angles_directly_from_rays(self):
        points = {k: tuple(map(Q, v)) for k, v in self.data["limit"]["points"].items()}
        edges = flat.edges(self.ref["faces"])

        def defect(p):
            rays = [sub(points[q if p == r else r], points[p]) for q, r in edges if p in (q, r)]
            self.assertEqual(len(rays), 3)
            return 2 * math.pi - math.fsum(
                math.atan2(abs(u[0] * v[1] - u[1] * v[0]), dot(u, v))
                for u, v in combinations(rays, 2)
            )

        self.assertAlmostEqual(defect("012"), 0, places=13)
        self.assertAlmostEqual(defect("045"), 0, places=13)
        self.assertAlmostEqual(sum(map(defect, flat.HULL)), flat.H_LIMIT, places=13)

    def test_strict_samples(self):
        rows = self.data["samples"]
        self.assertEqual([Q(r["t"]) for r in rows], [Q(1, 10**k) for k in range(1, 5)])
        for row in rows:
            d2 = Q(row["diameterSquared"])
            self.assertGreater(2500 * Q(row["minEdgeSquared"]), d2)
            self.assertGreater(100 * Q(row["minProjectedArea"]), d2)
        self.assertGreater(Q(rows[0]["volume"]) ** 2 * 10**6, Q(rows[0]["diameterSquared"]) ** 3)
        r = rows[-1]["approx"]
        self.assertAlmostEqual(r["K045"] * 10**8, 2, places=5)
        self.assertAlmostEqual(
            r["(1-C)/(V/D^3)^2"],
            self.data["limit"]["gapOverNormalizedVolumeSquaredApprox"],
            delta=0.4,
        )

    def test_parameter(self):
        for t in (Q(0), Q(1), Q(-1, 100), 0.1):
            with self.assertRaises(ValueError):
                flat.sample(self.ref, t)


if __name__ == "__main__":
    unittest.main()
