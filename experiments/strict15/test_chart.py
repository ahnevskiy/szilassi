"""Replay the local obstructions for 10.3, independently of the search binary."""
from copy import deepcopy
from fractions import Fraction
import gzip
import json
from pathlib import Path
import unittest

from . import audit, chart, check_chart, coordinates, local_box
from .evidence import verify_m

HERE = Path(__file__).parent / "evidence"


def read(name):
    return json.loads((HERE / name).read_bytes(), object_pairs_hook=audit.unique)


class ChartTest(unittest.TestCase):
    def test_examples(self):
        proofs = read("proofs.json")
        boxes = read("boxes.json")
        self.assertEqual(len(boxes), 25)
        self.assertEqual(len({tuple(map(tuple, r["planes"])) for r in boxes}), len(boxes))
        self.assertEqual(sorted(r["scheme"] for r in boxes[:16]), list(range(1, 17)))
        self.assertEqual(sum(isinstance(r["proof"], dict) for r in proofs), 1)
        for a, b in zip(proofs, boxes, strict=True):
            for key in ("scheme", "ref", "planes", "crossings"):
                self.assertEqual(a[key], b[key])
            self.assertEqual(a["ref"][1], a["scheme"])
            result = coordinates.check(a)
            self.assertTrue(result["generalPosition"])
            self.assertEqual(result["crossings"], a["crossings"])
            self.assertGreater(a["crossings"], 0)
            self.assertGreater(Fraction(b["radius"]), 0)
            self.assertTrue(b["support"])
            for row in (a, b):
                self.assertEqual(check_chart.verify(row, row["proof"]), row["length"])
        # Replay the threshold search as a separate regression check.
        row = boxes[11]
        result = local_box.bound(row)
        self.assertEqual(result["radius"], row["radius"])
        self.assertEqual(result["support"], row["support"])

    def test_reject_corruption(self):
        row = read("proofs.json")[11]
        proof = deepcopy(row["proof"])
        proof[0] = [[8, 9, 0.5]]
        with self.assertRaises(ValueError):
            check_chart.verify(row, proof)
        proof = deepcopy(row["proof"])
        proof[0][1][2] ^= 1
        with self.assertRaises(ValueError):
            check_chart.verify(row, proof)
        row = read("proofs.json")[-2]
        proof = deepcopy(row["proof"])
        proof["chains"].pop()
        with self.assertRaises(ValueError):
            check_chart.verify(row, proof)
        row = read("boxes.json")[11]
        for bad in [dict(row, radius="1/2"), dict(row, support=row["support"][1:])]:
            with self.assertRaises(ValueError):
                check_chart.verify(bad, row["proof"])

    def test_controls(self):
        data = json.loads((audit.MODELS.parent/"certificates.json").read_bytes())
        for name in ("tetrahedron", "szilassi"):
            rows = [r for _, r in sorted(data[name]["planes"].items())]
            planes = [[2000*v+pow(i+2, k, 17) for k, v in enumerate(row)]
                      for i, row in enumerate(rows)]
            case = dict(scheme=name, planes=planes)
            self.assertTrue(coordinates.check(case)["strict"])
            self.assertIsNone(local_box.bound(case))

    def test_five_edges(self):
        row = read("boxes.json")[11]
        example = read("five.json")
        self.assertEqual(row["ref"], ["g/repair", 12, 27, 28163])
        self.assertEqual(example["planes"], row["planes"])
        ends, _ = chart.edge_ends(row)
        def point(triple):
            return check_chart.solve([row["planes"][i] for i in triple])
        expected = [(3, 8, 7, 9, True), (7, 8, 3, 9, True), (6, 9, 8, 14, True),
                    (9, 14, 6, 8, True), (8, 9, 3, 7, False), (8, 9, 6, 14, False),
                    (8, 9, 3, 6, True)]
        for item, (i, j, u, v, separate) in zip(example["predicates"], expected, strict=True):
            self.assertEqual(item["edge"], [i,j])
            self.assertEqual(item["marks"], [u,v])
            a, b = [point(t) for t in ends[i,j]]
            k = next(k for k in range(3) if a[k] != b[k])
            inside = [int(min(a[k], b[k]) < point([i,j,x])[k] < max(a[k], b[k])) for x in (u,v)]
            self.assertEqual(inside, item["inside"])
            self.assertEqual(inside[0] != inside[1], separate)
            self.assertEqual(item["separate"], separate)

    def test_hamming(self):
        row = read("boxes.json")[11]
        spec = read("m12.json")
        self.assertEqual(row["planes"], spec["planes"])
        self.assertEqual(spec["word"], list(audit.inputs()["maps"])[11])
        self.assertEqual(row["ref"][1:], [spec["scheme"], spec["attempt"], spec["bestAt"]])
        payload = gzip.decompress((HERE/"m12-r12.bin.gz").read_bytes())
        self.assertEqual(verify_m.verify(spec, 12, payload),
                         dict(nodes=4764, split=1404, closed=42, packing=3318))
        with self.assertRaises(ValueError):
            verify_m.verify(spec, 13, payload)


if __name__ == "__main__":
    unittest.main()
