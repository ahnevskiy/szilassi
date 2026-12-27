"""Offline checks for the importer and the internal consistency of the report."""

import hashlib
import math
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from experiments.surfaces.verify import Invalid, load

from .witnesses import HERE, analyze, convert, read_source


def simplex():
    return dict(
        genus=0,
        planes=[[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [1, 1, 1, -1]],
        links={str(i): [f for f in range(4) if f != i] for i in range(4)},
    )


class ControlTests(unittest.TestCase):
    def test_exact_input_and_orientation(self):
        data = simplex()
        model = convert(data)
        self.assertEqual(model["vertices"]["0,1,3"], ["0", "0", "1"])
        row = analyze(data)
        self.assertTrue(row["strict"])
        self.assertEqual(row["H"], 4)
        self.assertEqual(row["positiveNonextreme"], {})
        data["genus"] = 1
        with self.assertRaisesRegex(Invalid, "genus mismatch"):
            analyze(data)

    def test_bad_planes_and_links(self):
        data = simplex()
        data["planes"][3] = [1, 0, 0, -2]
        with self.assertRaisesRegex(Invalid, "singular"):
            convert(data)
        data = simplex()
        data["links"]["0"] = [2, 2, 3]
        with self.assertRaisesRegex(Invalid, "invalid corner"):
            convert(data)

    def test_local_bytes_must_match_manifest(self):
        with tempfile.TemporaryDirectory() as root:
            directory = Path(root)
            path = directory / "demo.json"
            path.write_bytes(b"{}")
            expected = hashlib.sha1(b"blob 2\0{}", usedforsecurity=False).hexdigest()
            self.assertEqual(read_source(path.name, expected, directory), {})
            path.write_bytes(b"{}\n")
            with self.assertRaisesRegex(Invalid, "blob ID mismatch"):
                read_source(path.name, expected, directory)

    def test_offline_report(self):
        rows = load(HERE / "results.json")
        self.assertEqual(set(rows), set(load(HERE / "blobs.json")))
        good = [row for row in rows.values() if row["broad"]]
        other = [row for row in rows.values() if not row["broad"]]
        self.assertEqual((len(good), len(other)), (11, 20))
        for row in rows.values():
            self.assertEqual(row["valences"], [3])
            self.assertEqual(row["V"]-row["E"]+row["F"], 2-2*row["genus"])
            self.assertEqual(sum(row["pairCounts"].values()), math.comb(row["F"], 2))
            self.assertEqual(sum(int(k)*v for k, v in row["pairCounts"].items()), row["E"])
            self.assertEqual(len(row["positiveNonextreme"]), row["V"]-row["R"]-row["H"])
            self.assertEqual(sorted(v for v, w in row["positiveNonextreme"].items() if not w),
                             row["noWitness"])
        self.assertTrue(all(r["H"] == 4 and not r["noWitness"] for r in good))
        dimensions = Counter()
        for row in good:
            for v, dim in row["positiveHullFaceDimension"].items():
                dimensions[dim] += 1
                zeros = Counter(row["positiveNonextreme"][v].values())
                if dim == 1:
                    self.assertEqual(set(zeros), {2})
                else:
                    self.assertEqual(zeros, {0: 3, 1: 5})
        self.assertEqual(dimensions, {1: 44, 3: 4})
        self.assertEqual(sum(bool(r["noWitness"]) for r in other), 6)
        self.assertEqual(sum(len(r["noWitness"]) for r in other), 9)
        self.assertEqual(sum(r["H"] == 4 and bool(r["noWitness"]) for r in other), 2)


if __name__ == "__main__":
    unittest.main()
