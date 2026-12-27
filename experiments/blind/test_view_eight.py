"""Verify that the viewer uses both archived geometries without distortion."""

from collections import Counter
from fractions import Fraction
import json
import unittest

from experiments.surfaces.verify import det, dot, load, pairs, sub
from .view_eight import HERE, REGULAR, REPORTS, models, projective_view, render


class EightViewerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = models()

    def test_standalone_page_is_current(self):
        template = (HERE / "eight-viewer.html").read_text(encoding="utf-8")
        page = (HERE.parents[1] / "docs" / "eight.html").read_text(encoding="utf-8")
        self.assertEqual(render(template), page)

    def test_exact_intersections_and_boundaries(self):
        self.assertEqual([m["id"] for m in self.data], [11450969, 15093349])
        for m, (filename, _) in zip(self.data, REPORTS):
            report = load(HERE / filename)
            hit, = report["hits"]
            self.assertEqual(m["seed"], report["seed"])
            self.assertEqual(m["planes"], hit["planes"])
            self.assertEqual(len(m["labels"]), 24)
            self.assertEqual(len(m["points"]), len(m["exact"]))
            self.assertEqual(len(m["points"]), 24)
            for label, point, coords in zip(m["labels"], m["points"], m["exact"]):
                xyz = list(map(Fraction, coords))
                self.assertEqual(point, list(map(float, xyz)))
                on = [str(f) for f, (a, b, c, d) in enumerate(m["planes"])
                      if a*xyz[0] + b*xyz[1] + c*xyz[2] == d]
                self.assertEqual("".join(on), label)
            cycles = {str(f): [m["labels"][i] for i in cycle] for f, cycle in enumerate(m["faces"])}
            self.assertEqual(cycles, hit["faces"])

    def test_triangulation_and_shared_edges(self):
        for m in self.data:
            boundaries = Counter()
            triangles = Counter()
            for f, cycle in enumerate(m["faces"]):
                self.assertEqual(len(cycle), 9)
                for a, b in pairs(cycle):
                    boundaries[min(a, b), max(a, b), f] += 1
            for f, i, j, k in m["triangles"]:
                self.assertTrue({i, j, k}.issubset(m["faces"][f]))
                triangles.update(pairs([i, j, k]))
            self.assertEqual(len(m["triangles"]), 56)
            self.assertEqual(len(triangles), 168)
            self.assertTrue(all(n == triangles[j, i] == 1 for (i, j), n in triangles.items()))
            self.assertEqual(len(m["edges"]), 36)
            self.assertEqual(boundaries, Counter((i, j, f) for i, j, a, b in m["edges"] for f in (a, b)))
            contacts = Counter((a, b) for _, _, a, b in m["edges"])
            self.assertEqual(Counter(contacts.values()), {1: 20, 2: 8})
            self.assertEqual(m["doubleEdges"], [k for k, (_, _, a, b) in enumerate(m["edges"])
                                                if contacts[a, b] == 2])

    def test_reference_and_embedding(self):
        self.assertEqual([m["reference"] for m in self.data], [
            ["F3", "F6", "F7", "F2", "F4", "F5", "F8", "F1"],
            ["F3", "F7", "F6", "F4", "F5", "F1", "F8", "F2"],
        ])
        self.assertEqual(json.loads(render("@@MODELS@@")), self.data)
        for template in ("", "@@MODELS@@ + @@MODELS@@"):
            with self.assertRaises(ValueError):
                render(template)

    def test_projective_view(self):
        for m, labels in zip(self.data, (["034", "047", "125", "156"], ["035", "037", "124", "246"])):
            hull = m["hull"]
            self.assertEqual([m["labels"][i] for i in hull], labels)
            points = [list(map(Fraction, coords)) for coords in m["exact"]]
            mapped = projective_view(points, hull)
            self.assertEqual([tuple(mapped[i]) for i in hull], list(REGULAR))
            self.assertEqual(m["balanced"], [list(map(float, p)) for p in mapped])
            # Each face of the regular tetrahedron has equation v.p = -1,
            # with v the opposite corner. No interior point may reach it.
            for i, p in enumerate(mapped):
                if i not in hull:
                    self.assertTrue(all(dot(v, p) > -1 for v in REGULAR))
            for face in m["faces"]:
                p, q, r, *others = [mapped[i] for i in face]
                for x in others:
                    self.assertEqual(det(sub(q, p), sub(r, p), sub(x, p)), 0)
            with self.assertRaisesRegex(ValueError, "outside"):
                projective_view(points, [0, *hull[1:]])
