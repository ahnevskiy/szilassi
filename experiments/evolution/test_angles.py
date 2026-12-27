"""Regression tests for the limiting-angle classification and its printed table."""

import re
import unittest
from pathlib import Path

from experiments.evolution import check_angles as ca

NOTE = Path(__file__).resolve().parents[2] / "docs" / "18-curvature-angles.md"


class AngleLimitsTests(unittest.TestCase):
    def test_exact_profiles_and_approaches(self):
        count, profiles, counts, never, _ = ca.audit()
        self.assertEqual((count, len(profiles), len(never)), (52, 21, 10))
        self.assertEqual((max(counts), counts[14]), (14, 2))

    def test_printed_table(self):
        rows = {}
        values = {key: {} for key in ca.EVENTS}
        for line in NOTE.read_text(encoding="utf-8-sig").splitlines():
            if not re.match(r"^\| [A-Z] [0-6]{3} \|", line):
                continue
            fields = [cell.strip() for cell in line.split("|")[1:-1]]
            self.assertEqual(len(fields), 8)
            vertex, label = fields[0].split()
            self.assertNotIn(vertex, rows)
            rows[vertex] = label
            for index, cell in enumerate(fields[1:]):
                if str(index) not in label:
                    self.assertEqual(cell, "·")
                    continue
                if cell == "—":
                    continue
                pieces = re.findall(r"\$([^$]+)\$ \[([A-Z,]+)\]", cell)
                self.assertEqual(", ".join(f"${a}$ [{b}]" for a, b in pieces), cell)
                for angle, flags in pieces:
                    for flag in flags.split(","):
                        key = vertex + str(index)
                        self.assertNotIn(key, values[flag])
                        values[flag][key] = {"0": 0, r"\pi": 1, r"2\pi": 2}[angle]
        self.assertEqual(rows, ca.LABEL)
        for event, printed in values.items():
            self.assertEqual(printed, ca.expected(event))

    def test_non_angle_contact(self):
        # X lies in CR after I=L/alpha. All 42 corners still turn.
        w = ca.path("", True, False, ca.ZERO)
        pts = ca.realize(w)
        x, c, r = (pts[ca.LABEL[name]] for name in "XCR")
        a, b = ca.sub(x, c), ca.sub(r, c)
        self.assertFalse(any(ca.cross(a, b)))
        self.assertTrue(0 < ca.dot(a, b) < ca.dot(b, b))
        self.assertFalse(ca.angles(pts))


if __name__ == "__main__":
    unittest.main()
