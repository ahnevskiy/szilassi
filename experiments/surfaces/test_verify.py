"""Run from the repository root with python -m unittest experiments.surfaces.test_verify."""

import json
import math
import unittest
from collections import Counter
from fractions import Fraction as Q
from unittest.mock import patch

from . import widen
from .verify import EXAMPLES, MODELS, Invalid, certificates, load, pairs, section, verify


def sample(name):
    return load(MODELS / f"{name}.json")


def bipyramid(bottom):
    return {
        "vertices": dict(a=[1, 0, 0], b=[0, 1, 0], c=[-1, 0, 0],
                         d=[0, -1, 0], u=[0, 0, 1], v=bottom),
        "faces": {a+t: [a, b, t] for a, b in pairs("abcd") for t in "uv"},
    }


class ReferenceTests(unittest.TestCase):
    def test_validation_only(self):
        stored = load(MODELS.parent / "certificates.json")
        for name in EXAMPLES:
            with self.subTest(name=name):
                model = {**sample(name), **stored[name]}
                full = verify(model)
                expected = {key: full[key] for key in ("genus", "incidence")}
                with patch("experiments.surfaces.verify.angles") as angles:
                    self.assertEqual(verify(model, validation_only=True), expected)
                    angles.assert_not_called()

    def test_stored_certificates(self):
        stored = load(MODELS.parent / "certificates.json")
        self.assertEqual(stored, json.loads(certificates()))
        for name in EXAMPLES:
            verify({**sample(name), **stored[name]})

    def test_exact_and_angular_checks(self):
        for name, v, e, f, g, volume, reflex, folds, opening in (
            ("tetrahedron", 4, 6, 4, 0, "1/6", 0, 0, None),
            ("szilassi", 14, 21, 7, 1, "1124/15", 8, 5, 29.897161118),
            ("mizhaev", 24, 36, 8, 3, "4455360", 20, 14, 9.399730039),
            ("rost-vigh", 24, 36, 8, 3, "351105133/18170460", 20, 16, 19.286325411),
        ):
            with self.subTest(name=name):
                m = sample(name)
                r = verify(m, "strict" if f < 8 else "broad")
                self.assertEqual((r["V"], r["E"], r["F"], r["genus"]), (v, e, f, g))
                self.assertEqual(r["volume"], volume)
                self.assertEqual(set(r["valence"].values()), {3})
                self.assertEqual(len(r["contacts"]), f*(f-1)//2)
                self.assertEqual(len(r["folds"]), folds)
                self.assertEqual(len(r["cuts"]), reflex)
                self.assertTrue(r["saddleSignsExact"])
                self.assertEqual(len(r["saddles"]), reflex)
                self.assertEqual(set(r["saddles"]), {v for v, k in r["defects"].items() if k < 0})
                self.assertAlmostEqual(math.fsum(r["defects"].values()), math.tau*r["chi"], delta=1e-10)
                if opening is None:
                    self.assertIsNone(r["minOpening"])
                else:
                    self.assertAlmostEqual(opening, r["minOpening"], delta=1e-8)
                for label, cycle in r["faces"].items():
                    a, b, c, d = r["planes"][label]
                    for point in cycle:
                        x, y, z = map(Q, m["vertices"][point])
                        self.assertEqual(a*x+b*y+c*z, d)
                self.assertEqual(verify(r), r)
                self.assertEqual(r["strict"], f < 8)
                if f < 8:
                    self.assertEqual(r["pairCounts"], {"1":e})
                    continue
                self.assertEqual(r["pairCounts"], {"1":20, "2":8})
                self.assertEqual(set(r["arity"].values()), {9})
                self.assertEqual(Counter(Counter(c["face"] for c in r["cuts"]).values()), {2:4, 3:4})
                lengths = [len(c) for c in r["doubleCycles"]]
                self.assertEqual(lengths, [8] if name == "mizhaev" else [4, 4])
                with self.assertRaisesRegex(Invalid, "single edge"):
                    verify(m, "strict")

    def test_input_winding_is_free(self):
        m = sample("szilassi")
        expected = verify(m)
        m["faces"]["0"].reverse()
        m["faces"]["3"].reverse()
        result = verify(m)
        for key in ("volume", "planes", "folds", "cuts", "contacts"):
            self.assertEqual(result[key], expected[key])

    def test_isolated_shared_vertices_are_supported(self):
        m = bipyramid([0, 0, -1])
        r = verify(m, "surface")
        self.assertEqual(set(r["valence"].values()), {4})
        self.assertFalse(r["broad"])
        self.assertEqual(r["genus"], 0)
        self.assertEqual(r["pairCounts"], {"0":16,"1":12})
        self.assertTrue(any(c["vertices"] == ["u"] for c in r["contacts"]))
        with self.assertRaisesRegex(Invalid, "no shared edge"):
            verify(m)

    def test_closed_slice_includes_edges_touches_and_intervals(self):
        def scan(polygon):
            points = {str(i): (x, y, 0) for i, (x, y) in enumerate(polygon)}
            return section(list(points), points, ((0, 1, 0), 0), 0)
        shape = [(-4, -1), (-2, -1), (-2, 1), (0, 0), (2, 1), (2, -1),
                 (4, -1), (4, 2), (-4, 2)]
        self.assertEqual(scan(shape), [(-4, -2), (0, 0), (2, 4)])
        self.assertEqual(scan([(0, 0), (2, 0), (1, -3)]), [(0, 2)])
        self.assertEqual(scan([(0, -1), (1, 1), (3, -1)]), [(Q(1, 2), 2)])


class Rejections(unittest.TestCase):
    def test_damaged_coordinates_and_polygons(self):
        for label, value, error in (
            ("012", ["1", "3", "1/100000000000000000000"], "nonplanar"),
            ("012", ["1", "3", 0.1], "exact coordinates"),
            ("012", ["0", "3", "0"], "coincident vertices"),
            ("034", ["-1", "3", "0"], "consecutive collinear"),
        ):
            m = sample("szilassi")
            m["vertices"][label] = value
            with self.assertRaisesRegex(Invalid, error):
                verify(m)
        m = sample("szilassi")
        m["faces"]["0"][1:3] = ["034", "023"]
        with self.assertRaisesRegex(Invalid, "nonadjacent sides"):
            verify(m)
        m["faces"]["0"][1] = "023"
        with self.assertRaisesRegex(Invalid, "repeated vertex"):
            verify(m)

    def test_wrong_certificates(self):
        for key in ("planes", "contacts", "incidence"):
            model = verify(sample("mizhaev"))
            model[key] = {}
            for short in (False, True):
                with self.subTest(key=key, validation_only=short), self.assertRaisesRegex(
                        Invalid, "inconsistent "+key):
                    verify(model, validation_only=short)

    def test_illegal_face_intersections(self):
        for bad in ([2, 1, 2], ["1/2", "1/2", "1/2"]):
            for short in (False, True):
                with self.subTest(bad=bad, validation_only=short), self.assertRaisesRegex(
                        Invalid, "intersection differs"):
                    verify(bipyramid(bad), "surface", validation_only=short)
        flat = sample("tetrahedron")
        flat["vertices"]["Z"] = ["1/4", "1/4", "0"]
        with self.assertRaisesRegex(Invalid, "coincident planes"):
            verify(flat)

    def test_open_disconnected_and_pinched_surfaces(self):
        m = sample("szilassi")
        del m["faces"]["2"]
        with self.assertRaisesRegex(Invalid, "two incident"):
            verify(m)
        for joined, error in [(True, "vertex link"), (False, "disconnected")]:
            m = sample("tetrahedron")
            other = sample("tetrahedron")
            names = {k: "s"+k for k in other["vertices"]}
            if joined:
                names["O"] = "O"
            for k, point in other["vertices"].items():
                m["vertices"][names[k]] = [-int(x) - (0 if joined else 2) for x in point]
            for f, cycle in other["faces"].items():
                m["faces"]["s"+f] = [names[k] for k in cycle]
            with self.assertRaisesRegex(Invalid, error):
                verify(m, "surface")

    def test_projective_plane_is_nonorientable(self):
        # The six-vertex triangulation has two triangles per edge and disk stars.
        points = {str(i): [i, i*i, i**3] for i in range(1, 7)}
        faces = {s: list(s) for s in "123 124 135 146 156 236 245 256 345 346".split()}
        with self.assertRaisesRegex(Invalid, "nonorientable"):
            verify(dict(vertices=points, faces=faces), "surface")


class AffineTests(unittest.TestCase):
    def test_symmetries_and_analytic_bounds(self):
        widen.szilassi(widen.rays(sample("szilassi")))
        lo, hi = widen.mizhaev(widen.rays(sample("mizhaev")))
        self.assertEqual(hi - lo, Q(1, 2**60))
        self.assertTrue(35 < lo < hi < 36)
        self.assertEqual(widen.rost_vigh(widen.rays(sample("rost-vigh"))), Q(23, 40))

    def test_diagonal_grid(self):
        for name, expected in zip(EXAMPLES[1:], [(1, 1, 16), (6, 6, 1), (8, 1, 4)]):
            best = widen.grid(widen.rays(sample(name)))
            self.assertEqual(best[16][2], expected)
            self.assertLess(best[16][0], best[1][0])


if __name__ == "__main__":
    unittest.main()
