"""Regression checks for the catalogue and exact base comparisons."""

import unittest

from experiments.generator.base_shapes import HERE, analyze, load, profile, shape


class BaseShapesTests(unittest.TestCase):
    def test_similarity(self):
        q = [(1, 54), (42, 9), (45, 58), (12, 51), (37, 61), (16, 58)]
        reflected = [(10-y, 17-x) for x, y in q]
        other = reflected[3:] + reflected[:3]
        self.assertEqual(shape(q), shape(other[::-1]))
        self.assertEqual(shape(q, False), shape(other, False))
        scaled = [(3*x, 3*y) for x, y in other]
        self.assertEqual(shape(q), shape(scaled))
        self.assertNotEqual(shape(q, False), shape(scaled, False))
        self.assertNotEqual(shape(q), shape([(x+y, y) for x, y in q]))
        self.assertEqual(profile(q), 1)
        self.assertEqual(profile(other), 1)

    def test_base_types(self):
        self.assertEqual(profile([(48, 49), (1, 63), (4, 48), (28, 40), (64, 31), (64, 42)]), 0)
        self.assertEqual(profile([(29, 31), (16, 15), (55, 55), (28, 46), (41, 51), (10, 46)]), 2)

    def test_catalogue(self):
        summary = analyze()
        self.assertEqual(summary, load(HERE / "base-summary.json"))
        self.assertEqual(len(summary["faceProfiles"]), 21)
        self.assertEqual(summary["groups"]["random"]["formsByCuts"], [2676, 5620, 458])
        self.assertEqual(summary["groups"]["100m"]["forms"], 872)


if __name__ == "__main__":
    unittest.main()
