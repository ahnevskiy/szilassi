"""Fast checks of the public evidence and rejection of incomplete RUP proofs."""

import csv
import json
import subprocess
import sys
import unittest
from collections import Counter
from fractions import Fraction
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from experiments.curvature9 import replay


class ReplayTests(unittest.TestCase):
    def test_archived_hits_and_hull_labels(self):
        with (replay.ROOT / "sample.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.DictReader(stream))
        hits = [row for row in rows if row["trial"] != "reference"]
        self.assertEqual(len(rows), 45)
        self.assertEqual(Counter(row["type"] for row in hits),
                         {"mizhaev": 24, "rost-vigh": 19})
        report = json.loads((replay.ROOT / "complete8.json").read_bytes())
        self.assertEqual([int(row["trial"]) for row in hits],
                         [hit["trial"] for hit in report["hits"]])
        for row in rows:
            self.assertEqual(row["positive_vertices"], row["hull_vertices"])
            self.assertEqual((row["positive"], row["negative"]), ("4", "20"))
            self.assertEqual(row["interior"], "20")

    def test_all_choices_and_fingerprint(self):
        expected = json.loads(replay.EXPECTED.read_bytes())
        source = replay.ROOT / "energy/gap.json"
        table = json.loads(source.read_bytes())
        self.assertEqual(set(table["checks"]),
                         {"".join(t) for t in product("012", repeat=4)})
        self.assertEqual(replay.fingerprint(source), expected["energy/gap.json"])
        self.assertEqual(Fraction(65, 12) + Fraction(1, 48) - Fraction(38, 7),
                         Fraction(1, 112))
        with TemporaryDirectory() as folder:
            altered = Path(folder) / "changed.json"
            table["checks"]["0121"]["value_lo"] = "0"
            altered.write_text(json.dumps(table), encoding="utf-8")
            self.assertNotEqual(replay.fingerprint(altered), expected["energy/gap.json"])

    def test_rup_requires_a_justified_empty_clause(self):
        # The staged checker imports its sibling formula.py by name.
        source = """
from verify_rup import check_rup
base = [[1], [-1, 2], [-2]]
assert check_rup(base, [[]])
for cnf, steps in [(base, []), (base, [[2]]), (base[:-1], [[]])]:
    try:
        check_rup(cnf, steps)
    except AssertionError:
        continue
    raise RuntimeError("an invalid proof was accepted")
"""
        subprocess.run(
            [sys.executable, "-B", "-S", "-c", source],
            cwd=replay.ROOT / "combinatorics",
            check=True,
        )


if __name__ == "__main__":
    unittest.main()
