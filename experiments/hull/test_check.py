"""Check certificates by substitution, independently of the search."""

import json
import unittest
from fractions import Fraction as Q

from . import check


class HullTest(unittest.TestCase):
    def test_five_maxima(self):
        points = dict(
            a=(2, 0, 0),
            b=(0, 2, 0),
            c=(-2, -2, 0),
            d=(0, 0, 2),
            e=(0, 0, -2),
            inside=(0, 0, 0),
            mid=(1, 1, 0),
        )
        self.assertEqual(set(check.hull(points)), set("abcde"))

    def test_certificates(self):
        data = json.loads((check.HERE / "results.json").read_text("utf8"))
        models = {
            k: check.load(check.MODELS / (k + ".json")) for k in data["reference"]
        }
        samples = json.loads(
            (check.HERE.parent / "generator" / "solutions.json").read_text("utf8")
        )
        for row in samples:
            name = f"{row['series']}:{row['index']}"
            if name in data["selected"]:
                models[name] = check.reconstruct(row, models["szilassi"])
        for name, result in {**data["reference"], **data["selected"]}.items():
            points = {v: tuple(map(Q, p)) for v, p in models[name]["vertices"].items()}
            self.assertEqual(
                set(points), set(result["supports"]) | set(result["nonextreme"])
            )
            for v, normal in result["supports"].items():
                vals = {
                    w: sum(a * b for a, b in zip(normal, x)) for w, x in points.items()
                }
                self.assertGreater(vals[v], max(t for w, t in vals.items() if w != v))
            for v, cert in result["nonextreme"].items():
                weights = {u: Q(t) for u, t in cert["weights"].items()}
                self.assertNotIn(v, weights)
                self.assertEqual(sum(weights.values()), 1)
                self.assertGreater(min(weights.values()), 0)
                for i in range(3):
                    self.assertEqual(
                        points[v][i], sum(t * points[u][i] for u, t in weights.items())
                    )
                if cert["positive"]:
                    self.assertTrue(cert["witnesses"])
                for w, row in cert["witnesses"].items():
                    self.assertNotEqual(w, v)
                    self.assertLessEqual(max(map(Q, row)), 0)
                    for i in range(3):
                        self.assertEqual(
                            points[w][i] - points[v][i],
                            sum(
                                Q(t) * (points[u][i] - points[v][i])
                                for u, t in zip(cert["neighbors"], row)
                            ),
                        )
        rows = data["reference"]["szilassi"]["nonextreme"]
        self.assertIn("235", rows["012"]["witnesses"])
        self.assertIn("256", rows["045"]["witnesses"])
        self.assertFalse(rows["023"]["witnesses"])
        self.assertFalse(rows["023"]["positive"])

    def test_corpus(self):
        expected = json.loads((check.HERE / "results.json").read_text("utf8"))
        self.assertEqual(json.loads(json.dumps(check.run())), expected)
