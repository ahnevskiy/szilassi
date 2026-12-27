"""Regression tests for the contact dimensions and the two extra equalities."""

import unittest
from pathlib import Path

from experiments.evolution import check_contacts as cc
from experiments.evolution.check_angles import LABEL
from experiments.evolution.check_limits import replace, validate

NOTE = Path(__file__).resolve().parents[2] / "docs" / "22-curvature-contacts.md"


def lim(flags, i=False, m=False):
    return cc.Limit(cc.realize(cc.path(flags, i, m, cc.ZERO)))


class ContactTests(unittest.TestCase):
    def test_all_coincidence_profiles(self):
        import io
        from contextlib import redirect_stdout

        from .check_coincidences import audit

        with redirect_stdout(io.StringIO()):
            self.assertEqual(audit(), 76)

    def test_printed_table(self):
        rows = {}
        for flags, i, m in cc.families():
            w = cc.path(flags, i, m, cc.ZERO)
            model = cc.Limit(cc.realize(w))
            cc.metric_check(model.points)
            self.assertEqual(model.coincidences, cc.coincident_by_flags(flags, i, m, w))
            key = cc.code(flags, i, m)
            rows[key] = (
                cc.signature(model.contacts).split("/")
                + cc.signature(model.self_contacts).split("/")[:2]
            )
        self.assertEqual(len(rows), 52)
        self.assertEqual(len({tuple(r[:3]) for r in rows.values()}), 48)
        self.assertEqual(len({tuple(r) for r in rows.values()}), 52)
        printed = {}
        for line in NOTE.read_text(encoding="utf-8-sig").splitlines():
            if not line.startswith("| "):
                continue
            fields = [cell.strip() for cell in line.split("|")[1:-1]]
            if len(fields) == 6 and fields[0] in rows:
                self.assertNotIn(fields[0], printed)
                printed[fields[0]] = fields[1:]
        self.assertEqual(rows, printed)

    def test_extra_coincidences(self):
        checked = []
        for flag, pair, w in cc.exceptions():
            checked.append(pair)
            for tau in (cc.Q(1, 1000), cc.Q(1, 100000)):
                k = {"A": "lam", "B": "mu", "C": "alpha", "D": "beta"}[flag]
                wt = replace(w, **{k: tau if flag in "AB" else 1 - tau})
                validate(wt)
                cc.metric_check(cc.realize(wt))
        self.assertEqual(set(checked), {"UX", "GT", "TY", "EU"})

    def test_cut_point_and_coincident_planes(self):
        model = lim("", True)
        self.assertEqual(model.contacts, {"12": 0, "26": 0})
        self.assertEqual(model.self_contacts, {"3": 0})
        for i, j in model.contacts:
            cells = list(model.contact_cells(i, j))
            self.assertEqual(cells, [(0, (model.points[LABEL["X"]],))])
        model = lim("D", False, True)
        self.assertEqual(model.coincidences, ["SY"])
        self.assertEqual(
            {k for k, d in model.contacts.items() if d == 2}, {"01", "03", "04", "13", "14", "34"}
        )

    def test_exact_cells(self):
        # Check relative-interior witnesses for all nonempty contacts.
        for flags, low_i, low_m in (
            ("A", False, False),
            ("CSU", True, True),
            ("RT", True, False),
            ("D", False, True),
        ):
            m = lim(flags, low_i, low_m)
            for (i, j), expected in m.contacts.items():
                a, b = [m.points[v] for v in set(cc.faces[i]) & set(cc.faces[j])]
                cells = list(m.contact_cells(i, j))
                self.assertEqual(max(d for d, _ in cells), expected)
                for d, cell in cells:
                    p = tuple(sum(col) / len(cell) for col in zip(*cell))
                    self.assertTrue(cc.off_edge(p, a, b))
                    for f in (m.faces[i], m.faces[j]):
                        self.assertEqual(cc.dot(f.n, p), f.d)
                        self.assertTrue(f.contains(p))
                    self.assertEqual(len(cell), 2**d)
                    self.assertTrue(all(type(x) is cc.Q for x in p))

    def test_folded_boundary_parity(self):
        # A square and a zero-width spur. The spur is part of the limit.
        poly = ((0, 0), (1, 0), (2, 0), (1, 0), (1, 1), (0, 1))
        self.assertTrue(cc.inside((cc.Q(1, 2), cc.Q(1, 2)), poly))
        self.assertTrue(cc.inside((cc.Q(3, 2), 0), poly))
        self.assertFalse(cc.inside((cc.Q(3, 2), cc.Q(1, 2)), poly))


if __name__ == "__main__":
    unittest.main()
