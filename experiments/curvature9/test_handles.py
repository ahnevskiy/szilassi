"""Exact regression checks for the three openings in the Mizhaev viewer."""

import json
import unittest
from collections import Counter
from fractions import Fraction
from pathlib import Path

from experiments.surfaces import verify as geo


PAGE = Path(__file__).resolve().parents[2] / "docs" / "mizhaev-handles.html"


def intersection(point, direction, normal, offset):
    """Intersect the infinite line with the plane, rejecting coplanarity."""
    den = geo.dot(normal, direction)
    num = offset - geo.dot(normal, point)
    if not den:
        if not num:
            raise ValueError("the line lies in the plane")
        return None
    t = Fraction(num, den)
    return tuple(p + t * d for p, d in zip(point, direction))


def contains(polygon, normal, point):
    """Exact closed-polygon membership for a point in its plane."""
    # Project away a coordinate with nonzero normal component. A scanline
    # through the point may meet several separate parts of a concave face.
    drop = next(i for i, n in enumerate(normal) if n)
    x, y = (drop + 1) % 3, (drop + 2) % 3
    scan = tuple(int(i == y) for i in range(3)), point[y]
    segments = geo.section(list(range(len(polygon))), polygon, scan, x)
    return any(lo <= point[x] <= hi for lo, hi in segments)


def edge_key(edge):
    return tuple(sorted(map(int, edge)))


def cut_edges(vertices, faces, hole):
    """Map each transversely cut edge to its exact point in the slice."""
    n, h = hole["normal"], hole["offset"]
    distances = {v: geo.dot(n, p) - h for v, p in vertices.items()}
    if 0 in distances.values():
        raise ValueError("the slice passes through a vertex")
    result = {}
    for cycle in faces.values():
        for a, b in geo.pairs(cycle):
            if distances[a] * distances[b] < 0:
                result[edge_key((a, b))] = intersection(
                    vertices[a], geo.sub(vertices[b], vertices[a]), n, h
                )
    return result


def distance_squared(line, a, b):
    """Minimize |(a - p + t(b - a)) x d|^2 / |d|^2 on 0 <= t <= 1."""
    d = line["direction"]
    u = geo.cross(geo.sub(a, line["point"]), d)
    v = geo.cross(geo.sub(b, a), d)
    vv = geo.dot(v, v)
    t = min(1, max(0, Fraction(-geo.dot(u, v), vv))) if vv else 0
    w = tuple(x + t * y for x, y in zip(u, v))
    return Fraction(geo.dot(w, w), geo.dot(d, d))


class HandleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        page = PAGE.read_text(encoding="utf-8")
        _, data = page.split('<script id="geometry" type="application/json">')
        geometry = json.loads(data.split("</script>", 1)[0], parse_float=Fraction)
        cls.holes = geometry["holes"]
        cls.model = geometry["model"]
        cls.vertices, scale = geo.coordinates(cls.model)
        if scale != 1:
            raise ValueError("expected the reference integer coordinates")
        cls.faces = cls.model["faces"]
        cls.planes = {f: geo.face_plane(f, vs, cls.vertices) for f, vs in cls.faces.items()}

    def test_reference(self):
        self.assertEqual(self.model, geo.load(geo.MODELS / "mizhaev.json"))
        self.assertEqual(geo.verify(self.model, validation_only=True)["genus"], 3)
        self.assertEqual(len(self.holes), 3)

    def test_annular_sections(self):
        for i, hole in enumerate(self.holes):
            with self.subTest(section=i):
                n = hole["normal"]
                pts = cut_edges(self.vertices, self.faces, hole)
                rings = [[pts[edge_key(edge)] for edge in hole[k]] for k in ("outer", "inner")]
                # Each side supports its entire polygon strictly. The outer
                # polygon also contains every inner vertex strictly.
                outer, inner = rings
                for polygon in rings:
                    self.assertGreaterEqual(len(polygon), 3)
                    self.assertEqual(len(set(polygon)), len(polygon))
                    check = polygon + inner if polygon is outer else polygon
                    sides = [geo.det(geo.sub(b, a), geo.sub(p, a), n)
                             for a, b in geo.pairs(polygon) for p in check if p not in (a, b)]
                    self.assertTrue(min(sides) > 0 or max(sides) < 0)
                self.assertTrue(set(outer).isdisjoint(inner))

                # Independently intersect all face polygons with the cutting
                # plane, pairing crossings in order along each common line.
                actual = Counter()
                for face, cycle in self.faces.items():
                    hits = [pts[key] for key in map(edge_key, geo.pairs(cycle)) if key in pts]
                    if not hits:
                        continue
                    direction = geo.cross(n, self.planes[face][0])
                    axis = next(k for k, x in enumerate(direction) if x)
                    hits.sort(key=lambda p: p[axis])
                    self.assertEqual(len(hits) % 2, 0)
                    for a, b in zip(hits[::2], hits[1::2]):
                        actual[frozenset((a, b))] += 1
                expected = Counter(frozenset(edge) for ring in rings for edge in geo.pairs(ring))
                self.assertEqual(actual, expected)

    def test_clear_lines(self):
        for i, hole in enumerate(self.holes):
            for face, cycle in self.faces.items():
                with self.subTest(line=i, face=face):
                    n, h = self.planes[face]
                    q = intersection(hole["point"], hole["direction"], n, h)
                    if q is not None:
                        self.assertFalse(contains([self.vertices[v] for v in cycle], n, q))

    def test_clearance(self):
        # A disjoint line can minimize distance at an interior point of a
        # face only if parallel to its plane. Then the same distance is
        # attained on the boundary, so checking every edge suffices.
        edges = {tuple(sorted(e)) for vs in self.faces.values() for e in geo.pairs(vs)}
        distances = [min(distance_squared(line, self.vertices[a], self.vertices[b])
                         for a, b in edges) for line in self.holes]
        self.assertEqual(distances, [Fraction(4608, 17), Fraction(189225, 70094),
                                     Fraction(4608, 17)])

    def test_intersection_matrix(self):
        # Each line closes outside a ball containing all three disks. Its
        # mod-two linking numbers with their rims form one identity row.
        matrix = []
        for hole in self.holes:
            pts = cut_edges(self.vertices, self.faces, hole)
            disk = [pts[edge_key(edge)] for edge in hole["inner"]]
            n, h = hole["normal"], hole["offset"]
            row = []
            for line in self.holes:
                q = intersection(line["point"], line["direction"], n, h)
                row.append(int(q is not None and contains(disk, n, q)))
            matrix.append(row)
        self.assertEqual(matrix, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])


if __name__ == "__main__":
    unittest.main()
