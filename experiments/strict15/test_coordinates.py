"""Controls for the 10.3 reconstruction, including the 10.2 displacement grid."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from . import audit, coordinates
from ..surfaces import verify as exact


def fixture(name):
    data = json.loads((audit.MODELS.parent / "certificates.json").read_bytes())
    return [row for _, row in sorted(data[name]["planes"].items())]


def perturbed(name):
    # Same perturbation as test_contacts, converted from (n,-h) to (n,h).
    return [[10**6*x + (i+2)**k * (-1 if k == 3 else 1)
             for k, x in enumerate(row)] for i, row in enumerate(fixture(name))]


def lattice_count(model):
    """Alternative projection and the repo's closed-segment tests."""
    pts, _ = exact.coordinates(model)
    counts = []
    for row in model["faces"].values():
        a, b, c = [pts[v] for v in row[:3]]
        n = exact.cross(exact.sub(b, a), exact.sub(c, a))
        drop = max(range(3), key=lambda k: abs(n[k]))
        xy = [tuple(x for k, x in enumerate(pts[v]) if k != drop) for v in row]
        sides = list(exact.pairs(xy))
        hits = sum(exact.overlaps(*sides[i], *sides[j])
                   for i, j in combinations(range(len(row)), 2)
                   if j-i not in (1, len(row)-1))
        counts.append(hits)
    return counts


class ReconstructionTest(unittest.TestCase):
    def test_exact_fixtures(self):
        for name, n, genus, general in [("tetrahedron", 4, 0, True), ("szilassi", 7, 1, False)]:
            data = dict(scheme=name, planes=fixture(name))
            r = coordinates.check(data, details=True)
            self.assertTrue(r["strict"])
            self.assertEqual((r["genus"], r["generalPosition"]), (genus, general))
            self.assertEqual(r["perFace"], [0]*n)
            self.assertEqual(r["contacts"], dict(tested=n*(n-1)//2, proper=n*(n-1)//2, bad=0))
            self.assertEqual(r["crossingPairs"], [])
            self.assertEqual(r["badPairs"], [])
            self.assertEqual(r["simple"], n)
            self.assertEqual(r["degenerateFaces"], [])
            # Original vertex coordinates, including the sign of the affine term.
            expected = exact.load(audit.MODELS / (name + ".json"))["vertices"]
            self.assertEqual({tuple(map(Fraction, p)) for p in expected.values()},
                             {tuple(map(Fraction, p)) for p in r["model"]["vertices"].values()})
            self.assertTrue(coordinates.check(data, fast=True)["strict"])
            exact.verify(r["model"], mode="strict", validation_only=True)

    def test_positive_and_negative_controls(self):
        for name in ("tetrahedron", "szilassi"):
            P = perturbed(name)
            r = coordinates.check(dict(scheme=name, planes=P))
            self.assertTrue(r["generalPosition"] and r["strict"])
        P = perturbed("szilassi")
        P[0][0] -= 12 * 10**6
        record = dict(scheme="szilassi", planes=P)
        r = coordinates.check(record, details=True)
        self.assertEqual(r["perFace"], [1, 1, 1, 0, 2, 0, 0])
        self.assertEqual(r["badPairs"], [[5, 6]])
        self.assertEqual(r["contacts"], dict(tested=3, proper=2, bad=1))
        self.assertEqual((r["strict"], r["simple"], r["crossings"]), (False, 3, 5))
        self.assertEqual(len(r["crossingPairs"]), r["crossings"])
        # Arbitrary-precision, independently rescaled plane equations.
        scaled = [[x * (-10**35-7)**(i+1) for x in row] for i,row in enumerate(P)]
        self.assertEqual(coordinates.check(dict(scheme="szilassi", planes=scaled), details=True), r)
        fast = coordinates.check(record, fast=True)
        self.assertIsNone(fast["contacts"])
        self.assertEqual(fast["perFace"], r["perFace"])

    def test_displacements(self):
        base = perturbed("szilassi")
        tally = Counter()
        for i in range(7):
            for j in range(4):
                for step in (-12, -6, -3, -2, -1, 1, 2, 3, 6, 12):
                    P = [row[:] for row in base]
                    P[i][j] += step*10**6
                    r = coordinates.check(dict(scheme="szilassi", planes=P), details=True)
                    self.assertTrue(r["generalPosition"])
                    self.assertEqual(r["perFace"], lattice_count(r["model"]))
                    self.assertEqual(r["crossings"], len(r["crossingPairs"]))
                    self.assertEqual(r["contacts"]["bad"], len(r["badPairs"]))
                    tally.update(crossings=r["crossings"], simple=r["simple"], strict=r["strict"],
                                 **r["contacts"])
        # Recorded counts for the 280 additional cases. The two unshifted
        # controls add 6+21 proper pairs to reproduce all 2750 in step 10.2.
        self.assertEqual(tally, dict(simple=1274, crossings=1065, strict=44,
                                     tested=2723, proper=2480, bad=243))

    def test_defective_inputs(self):
        P = fixture("tetrahedron")
        P[1] = P[2]
        singular = coordinates.check(dict(scheme="tetrahedron", planes=P))
        self.assertIsNone(singular["crossings"])
        self.assertFalse(singular["generalPosition"] or singular["strict"])
        self.assertIn("no unique point", singular["error"])
        P = fixture("tetrahedron")
        P[0][3] = 0  # all four planes pass through one point
        collapsed = coordinates.check(dict(scheme="tetrahedron", planes=P))
        self.assertEqual(collapsed["degenerateFaces"], [0, 1, 2, 3])
        self.assertFalse(collapsed["generalPosition"] or collapsed["strict"])
        self.assertEqual(collapsed["simple"], 0)
        for scheme in [True, 1.0, 0, 17, "01"]:
            with self.assertRaises(ValueError):
                coordinates.check(dict(scheme=scheme, planes=P))
        for bad in [P[:3], P + P, [[0, 0, 0, 1]]*4, [[True, 0, 1, 1]]*4]:
            with self.assertRaises(ValueError):
                coordinates.check(dict(scheme="tetrahedron", planes=bad))

    def test_catalogue_order(self):
        for i, word in enumerate(audit.inputs()["maps"], 1):
            faces, labels = coordinates.topology(i)
            self.assertEqual(sorted(labels.values()), sorted(word.split()))
            self.assertEqual(len(faces), 15)
            self.assertEqual(len(labels), 70)
            self.assertTrue(all(len(cycle) == 14 for cycle in faces.values()))

    def test_cli_batch(self):
        samples = [dict(scheme=s, planes=fixture(s), seed=42)
                   for s in ("szilassi", "tetrahedron", "szilassi")]
        with tempfile.TemporaryDirectory() as d:
            src, dst = Path(d)/"input.json", Path(d)/"output.json"
            src.write_text(json.dumps(samples), encoding="utf-8-sig")
            subprocess.run([sys.executable, "-B", coordinates.__file__, str(src),
                            "-o", str(dst), "--fast"], cwd=d, check=True)
            self.assertEqual(json.loads(dst.read_bytes()),
                             [coordinates.check(x, fast=True) for x in samples])
