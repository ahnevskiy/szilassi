import json
import unittest
from itertools import combinations

from . import audit, charts, large


class TopologyTest(unittest.TestCase):
    def test_independent_counts(self):
        slopes = list(audit.orders())
        self.assertEqual(len(set(slopes)), 556)
        for row in charts.enumerate_models():
            d = row["double"]
            counts = row["counts"]
            second = audit.scan(d, slopes)
            for key in ("charts", "types", "no_overlap", "simple"):
                self.assertEqual(counts[key], second[key])
            self.assertEqual(counts["orders"], second["directions"])
            self.assertEqual(counts["line"], 0)
            self.assertEqual(second["ordered"], 0)
            self.assertEqual(second["direct_simple"], 0)

    def test_labels_and_orientation(self):
        triangles = list(combinations(range(4), 3))
        key, order, _ = large.catalog_key(4, triangles)
        self.assertEqual(order, 24)
        self.assertEqual(
            key, large.catalog_key(4, [row[::-1] for row in triangles[::-1]])[0]
        )
        with self.assertRaises(ValueError):
            large.catalog_key(4, triangles[:-1])

    def test_reference_corpus(self):
        result = large.run()
        self.assertEqual(
            result, json.loads((large.HERE / "large.json").read_text("utf8"))
        )
        self.assertEqual(result["maps12"]["count"], 59)
        self.assertEqual(result["sample15"]["classes"], 16)
        for word, order in result["sample15"]["maps"].items():
            self.assertEqual(order % 5, 0)
            self.assertEqual(len(large.unpack(word)), 70)
