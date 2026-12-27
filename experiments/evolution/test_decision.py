"""Replay all geometric constraints exactly and check the angular comparator."""

import operator
import unittest
from fractions import Fraction as Q
from itertools import combinations

from experiments.surfaces.verify import dot, sub

from . import decision as dec
from . import projective as p
from .concentration import CANDIDATE, HULL, concentration, intersect


class Replay:
    def __init__(self, test):
        self.testcase = test
        self.values = {
            "k": p.K,
            "gamma": p.G,
            "delta": 1 / p.T,
            "u": p.T * p.ALPHA / (1 + p.T * p.ALPHA),
            "v": p.T * p.BETA / (1 + p.T * p.BETA),
            "ell": p.T * p.P,
            "m": p.T * p.N,
            "i": p.I,
            "j": p.J,
            "cx": Q(1, 2),
            "cy": p.Y / p.X,
            "dx": Q(1, 2),
            "dy": p.Z / p.X,
            "dz": p.H / p.X,
        }
        pts, _ = p.configuration(p.T)
        for label in pts.keys() - set(HULL):
            a, b, c, w = p.weights(label)
            for i, t in enumerate((a, b, c, p.T * w)):
                self.values[f"b{label}_{i}"] = t / (1 + p.T * w)
        ds = [sub(a, b) for a, b in combinations(pts.values(), 2)]
        self.values["diameter2"] = max(dot(d, d) for d in ds) / (p.X * p.X)

    def test(self, op, left, right=0):
        self.testcase.assertTrue(
            {
                "=": operator.eq,
                ">=": operator.ge,
                "<=": operator.le,
                ">": operator.gt,
                "<": operator.lt,
            }[op](left, right)
        )

    def real(self, name):
        return self.values[name]

    def one_of(self, value, choices):
        self.testcase.assertIn(value, choices)

    @staticmethod
    def bind(x):
        return x


class DecisionTests(unittest.TestCase):
    def test_full_witness(self):
        replay = Replay(self)
        pts = dec.strict_points(replay)
        dec.thresholds(replay, pts)
        actual, _ = p.configuration(p.T)
        self.assertEqual(pts, {v: tuple(t / p.X for t in pt) for v, pt in actual.items()})
        self.assertGreater(dec.margin(pts, Q(".99795416695418234")).lo, 0)
        self.assertLess(dec.margin(pts, Q(".99795416695418237")).hi, 0)
        self.assertLess(dec.margin(pts, Q(488, 489)).hi, 0)

    def test_against_atan(self):
        pts = {
            label: intersect(CANDIDATE, label)
            for label in {v for f in dec.FACES.values() for v in f}
        }
        (lo, hi), _ = concentration(pts, dec.FACES)
        for threshold in (
            Q(1, 128),
            Q(1, 2),
            Q(2, 3),
            Q(63, 64),
            Q(255, 256),
            Q(488, 489),
            Q(99, 100),
            Q(9999, 10000),
        ):
            self.assertTrue(threshold < lo or threshold > hi)
            self.assertEqual(dec.margin(pts, threshold).sign(), 1 if threshold < lo else -1)

    def test_export(self):
        task = dec.query(Q(488, 489))
        self.assertTrue(task.startswith("(set-logic QF_NRA)\n"))
        self.assertTrue(task.endswith("(check-sat)\n"))
        self.assertEqual(task.count("("), task.count(")"))
        self.assertNotIn("(/ ", task)
        self.assertEqual(len(dec.EDGES), 21)
        for q in (Q(0), Q(1), Q(-1, 2), Q(3, 2)):
            with self.assertRaises(ValueError):
                dec.query(q)


if __name__ == "__main__":
    unittest.main()
