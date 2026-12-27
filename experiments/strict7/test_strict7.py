"""Run with python -B -m unittest -v in this directory."""

import json
import unittest
from copy import deepcopy
from itertools import permutations

if __package__:
    from . import audit, reference, verify
else:
    import audit
    import reference
    import verify


class StrictSeven(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.saved = json.loads(verify.CERT.read_text(encoding="utf-8"))

    def test_complete_recalculation(self):
        actual = verify.compute()
        self.assertEqual(actual["gluings"]["labelled"], 120)
        self.assertEqual(actual["gluings"]["orbits"], 1)
        self.assertEqual(actual["gluings"]["fixed_cycle"], [
            "124 135 136 145 235 246 256 346",
            "125 134 135 146 236 245 246 356",
        ])
        self.assertEqual(actual["counts"], {"gp": 27240, "simple_faces": 2758, "bound": 21})
        self.assertEqual(actual["profiles"], {
            "0111122": 21, "1112223": 1764, "1122222": 945, "2222223": 28,
        })
        self.assertEqual(actual, self.saved)

    def test_scalar_certificates(self):
        audit.audit(self.saved)

    def test_reject_corrupt_certificate(self):
        for key in ("sign", "coefficient", "corner", "witness", "duplicate"):
            with self.subTest(key=key):
                damaged = deepcopy(self.saved)
                c = damaged["cases"][0]
                item = c["nonextreme"][0]
                if key == "sign":
                    c["brackets"] = "-" + c["brackets"][1:]
                elif key == "coefficient":
                    item["coefficient_signs"][0] = 1
                elif key == "corner":
                    c["reflex_by_face"] = dict.fromkeys("0123456", [])
                elif key == "witness":
                    item["w"] = item["v"]
                elif key == "duplicate":
                    damaged["cases"][-1] = c
                with self.assertRaises(ValueError):
                    audit.audit(damaged)

    def test_exact_embedding_and_stretch(self):
        self.assertEqual(reference.reference(self.saved), {
            "012": 0, "045": 0, "124": 2, "145": 2, "235": 2, "256": 2,
        })

    def test_all_orders_of_a_bracket(self):
        for perm in permutations("0123"):
            s = "".join(perm)
            self.assertEqual(audit.ordered({"0123": 1}, s), (-1)**verify.parity(s))

    def test_truth_table_layout(self):
        for n in range(1, 10):
            mask, columns = verify.bit_columns(n)
            self.assertEqual(mask.bit_count(), 1 << n)
            for k in range(1 << n):
                row = sum(((column >> k) & 1) << i for i, column in enumerate(columns))
                self.assertEqual(k, row)

    def test_opposite_octant_is_not_necessary_for_a_saddle(self):
        # Exhibit 023 as a convex combination and independently rule out every w.
        p = {v: reference.point(v) for v in verify.A}
        v = p["023"]
        self.assertEqual(tuple((4*a+b+c)/6 for a, b, c in
                               zip(p["124"], p["235"], p["256"])), v)
        basis = [reference.sub(p[u], v) for u in verify.NEIGHBORS["023"]]
        for w in set(p.values()) - {v}:
            self.assertGreater(max(reference.solve(basis, reference.sub(w, v))), 0)


if __name__ == "__main__":
    unittest.main()
