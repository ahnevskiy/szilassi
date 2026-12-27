"""Combinatorial type counts for already verified eight-plane hits."""

import unittest
from unittest.mock import patch

from experiments.surfaces.verify import MODELS, load, verify
from . import display
from .display import type_counts


def numbered_hit(name, order="01234567"):
    model = verify(load(MODELS / f"{name}.json"))
    numbers = dict(zip(sorted(model["faces"]), order, strict=True))
    labels = {
        v: "".join(sorted(numbers[f] for f in faces))
        for v, faces in model["incidence"].items()
    }
    return {"faces": {
        numbers[f]: [labels[v] for v in cycle]
        for f, cycle in model["faces"].items()
    }}


class TypeCountsTests(unittest.TestCase):
    def test_no_hits(self):
        self.assertEqual(type_counts({"hits": []}), {})

    def test_counts_models_once_across_relabellings(self):
        hits = []
        for name in ("mizhaev", "rost-vigh"):
            original = numbered_hit(name)
            self.assertEqual(type_counts({"hits": [original]}), {name: 1})
            renamed = numbered_hit(name, "60417253")
            for f, cycle in renamed["faces"].items():
                cycle[:] = cycle[2:] + cycle[:2]
                if int(f) % 2:
                    cycle.reverse()
            hits.extend([original, renamed])
        self.assertEqual(type_counts({"hits": hits}), {"mizhaev": 2, "rost-vigh": 2})

    def test_matching_vertex_triples_alone_is_insufficient(self):
        # Synthetic negative control with unchanged incidences and face sizes.
        hit = numbered_hit("rost-vigh")
        cycle = hit["faces"]["0"]
        cycle[0], cycle[1] = cycle[1], cycle[0]
        self.assertEqual(type_counts({"hits": [hit]}), {"other": 1})

    def test_summary_from_committed_reports(self):
        counts = {}
        for model in ("mizhaev", "rost-vigh", "mizhaev"):
            display.add_types(counts, {"start": 1, "hits": [numbered_hit(model)]}, self.fail)
        self.assertEqual(counts, {"mizhaev": 2, "rost-vigh": 1})
        html = display.breakdown({"hits": 3, "byType": counts})
        self.assertIn("Мижаев V2</span><b>2</b><small>66,7 %", html)
        self.assertIn("Röst–Vígh</span><b>1</b><small>33,3 %", html)
        self.assertIn("Без совпадения</span><b>0</b>", html)
        self.assertNotIn("Не проверено", html)

    def test_reporting_failure_does_not_count_as_a_new_type(self):
        logs = []
        counts = {"other": 1}
        with patch.object(display, "type_counts", side_effect=ValueError("test")):
            display.add_types(counts, {"start": 101, "hits": [{}, {}]}, logs.append)
        self.assertEqual(counts, {"other": 1, "unclassified": 2})
        self.assertIn("101", logs[0])
        html = display.breakdown({"hits": 3, "byType": counts})
        self.assertIn("Не проверено</span><b>2</b>", html)
        self.assertIn("Без совпадения</span><b>1</b>", html)

    def test_initial_and_legacy_snapshots(self):
        self.assertNotIn("%", display.breakdown({"hits": 0, "byType": {}}))
        self.assertIn("Не проверено</span><b>5</b>", display.breakdown({"hits": 5}))
