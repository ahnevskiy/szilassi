"""Reproducibility and tamper checks for blind search certificates."""

import hashlib
import json
import unittest
from collections import Counter
from copy import deepcopy
from pathlib import Path
from unittest.mock import patch

from .compare import compare
from .identify import identify
from .seven_index import INDEX, audit
from .verify import arrangement, check, draw_planes
from experiments.surfaces.verify import load


def example():
    # Fixed independent test vector. Any four planes in general position
    # bound a tetrahedron. No coordinates are supplied to the verifier.
    hit = dict(trial=1, planes=[[-1, -7, 5, 0], [-4, 7, 0, 7],
                               [3, 2, -4, -4], [8, -7, -1, -2]],
               faces={"0": ["012", "013", "023"], "1": ["012", "013", "123"],
                      "2": ["012", "023", "123"], "3": ["013", "023", "123"]})
    return dict(algorithm="blind-planes-v1", seed=0, faces=4, bound=8,
                start=1, trials=1, genus=-1, hits=[hit],
                counts=dict(degenerate=0, empty=0, found=1))


class BlindVerificationTests(unittest.TestCase):
    def test_completed_seven_index(self):
        data = INDEX.read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "ae12aa5a633114bc8b1642e2f6e929759af421e0c23688d3d15fa932d89e6957")
        summary = audit(json.loads(line) for line in data.splitlines())
        self.assertEqual(summary["counts"]["found"], 376674)

    def test_eight_plane_snapshot(self):
        folder = Path(__file__).parent
        data = (folder / "eight-15100000.jsonl").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "a83da7b59b5adcb92e10334be2dbcb8c124382ec47566f645c8e9287b1be7323")
        counts = Counter()
        successes = []
        for i, line in enumerate(data.splitlines(keepends=True)):
            report = json.loads(line)
            self.assertEqual((report["seed"], report["faces"], report["start"], report["trials"]),
                             (2026122718, 8, 10001 + i*50000, 50000))
            counts.update(report["counts"])
            if check(report)["verifiedHits"]:
                successes.append(line)
        self.assertEqual(counts, {"degenerate": 25433, "empty": 15074565, "found": 2})
        self.assertEqual(successes, [(folder / name).read_bytes() for name in
                                     ("eight-first.json", "eight-second.json")])
        case, = identify(json.loads(successes[1]))["cases"]
        self.assertEqual(case["trial"], 15093349)
        self.assertEqual(case["hitToReference"]["rost-vigh"], [])
        self.assertEqual(len(case["hitToReference"]["mizhaev"]), 4)

    def test_first_eight_plane_hit(self):
        report = load(Path(__file__).with_name("eight-first.json"))
        self.assertEqual(check(report)["byGenus"], {"3": 1})
        case, = identify(report)["cases"]
        self.assertEqual(case["trial"], 11450969)
        matches = case["hitToReference"]
        self.assertEqual(matches["rost-vigh"], [])
        self.assertEqual(len(matches["mizhaev"]), 4)
        self.assertIn(("F3", "F6", "F7", "F2", "F4", "F5", "F8", "F1"), matches["mizhaev"])

    def test_validation_only(self):
        for report in (example(), load(Path(__file__).with_name("seven.json"))):
            with self.subTest(faces=report["faces"]):
                expected = check(report)
                with patch("experiments.surfaces.verify.angles") as angles:
                    self.assertEqual(check(report, validation_only=True), expected)
                    angles.assert_not_called()

    def test_validation_only_preserves_failures(self):
        bad_seed, bad_face, duplicate, wrong_genus = (example() for _ in range(4))
        bad_seed["hits"][0]["planes"][0][3] = 1
        bad_face["hits"][0]["faces"]["0"][1] = "012"
        duplicate["hits"].append(deepcopy(duplicate["hits"][0]))
        wrong_genus["genus"] = 1
        for report in (bad_seed, bad_face, duplicate, wrong_genus):
            with self.subTest(report=report):
                with self.assertRaises(ValueError) as original:
                    check(report)
                with self.assertRaises(ValueError) as short:
                    check(report, validation_only=True)
                self.assertEqual(str(original.exception), str(short.exception))

    def test_archive_and_replay(self):
        report = load(Path(__file__).with_name("seven.json"))
        match = identify(report)
        self.assertEqual((match["hits"], match["labelled"], match["matches"]), (47, 36, 47))
        first = report["hits"][0]
        self.assertEqual(first["trial"], 285)
        self.assertEqual(len(first["faces"]), 7)
        self.assertEqual({len(c) for c in first["faces"].values()}, {6})
        report.update(start=285, trials=1, hits=[first],
                      counts=dict(degenerate=0, empty=0, found=1),
                      trace=[dict(trial=285, planes=first["planes"], outcome="found")])
        self.assertEqual(compare(report)["byGenus"], {"1": 1})
        # A consistent-looking false negative must fail exact enumeration.
        report.update(hits=[], counts=dict(degenerate=0, empty=1, found=0))
        report["trace"][0]["outcome"] = "empty"
        with self.assertRaisesRegex(ValueError, "oracle"):
            compare(report)

    def test_draw(self):
        planes = example()["hits"][0]["planes"]
        self.assertEqual(draw_planes(0, 1, 4, 8), planes)
        # The first word is zero and must be rejected for width 17.
        self.assertEqual(draw_planes(0x61C8864680B583EB, 1, 4, 8), planes)
        self.assertEqual(draw_planes(2**64 - 1, 1234567, 4, 8),
                         [[7, -5, -1, -4], [6, 8, 6, -5],
                          [-1, -5, 5, 6], [-7, 3, 6, -6]])

    def test_success_and_genus(self):
        report = example()
        result = check(report, check_degenerate=True)
        self.assertEqual((result["found"], result["verifiedHits"]), (1, 1))
        self.assertEqual(result["byGenus"], {"0": 1})
        report["genus"] = 0
        self.assertEqual(check(report)["byGenus"], {"0": 1})
        report["genus"] = 1
        with self.assertRaisesRegex(ValueError, "genus"):
            check(report)

    def test_bad_planes(self):
        report = example()
        report["hits"][0]["planes"][0][3] = False  # False == 0 in Python.
        with self.assertRaisesRegex(ValueError, "seed"):
            check(report)
        report = example()
        report["seed"] = 1
        with self.assertRaises(ValueError):
            check(report)

    def test_incidence_and_geometry(self):
        for cycle in (["012", "013", "123"], ["012", "013", "032"],
                      ["012", "013", "013"], ["012", "013"]):
            with self.subTest(cycle=cycle), self.assertRaises(ValueError):
                report = example()
                report["hits"][0]["faces"]["0"] = cycle
                check(report)

    def test_duplicates(self):
        report = example()
        copy = deepcopy(report["hits"][0])
        copy["faces"]["0"].reverse()
        copy["faces"]["1"] = ["013", "123", "012"]
        report["hits"].append(copy)
        with self.assertRaisesRegex(ValueError, "duplicate embedding"):
            check(report)

    def test_distinct_trials(self):
        report = example()
        report.update(trials=2, counts=dict(degenerate=0, empty=0, found=2))
        second = deepcopy(report["hits"][0])
        second.update(trial=2, planes=draw_planes(0, 2, 4, 8))
        report["hits"].append(second)
        self.assertEqual(check(report)["byGenus"], {"0": 2})
        report["hits"].reverse()
        with self.assertRaisesRegex(ValueError, "unordered"):
            check(report)

    def test_bad_metadata(self):
        for key, value in (("seed", -1), ("seed", 2**64), ("start", 2**48+1),
                           ("trials", 0), ("bound", 129), ("genus", False),
                           ("faces", 9), ("algorithm", "other"), ("hits", [])):
            with self.subTest(key=key), self.assertRaises(ValueError):
                check({**example(), key: value})
        report = example()
        report["counts"]["found"] = True
        with self.assertRaisesRegex(ValueError, "counts"):
            check(report)

    def test_degenerate(self):
        # Four planes through the origin, any three normals independent.
        self.assertIsNone(arrangement([[1, 0, 0, 0], [0, 1, 0, 0],
                                       [0, 0, 1, 0], [1, 1, 1, 0]]))
        report = example()
        report.update(bound=3, hits=[], counts=dict(degenerate=1, empty=0, found=0))
        # The normals of the first three drawn planes are dependent.
        self.assertEqual(check(report, check_degenerate=True)["byGenus"], {})
        report.update(counts=dict(degenerate=0, empty=1, found=0))
        self.assertFalse(check(report)["degenerateChecked"])
        with self.assertRaisesRegex(ValueError, "degenerate count"):
            check(report, check_degenerate=True)
        with self.assertRaisesRegex(ValueError, "degenerate count"):
            check(report, check_degenerate=True, validation_only=True)


if __name__ == "__main__":
    unittest.main()
