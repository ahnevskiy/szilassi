"""Rebuild docs/eight.html from the two archived eight-plane reports.

Run python -B -m experiments.blind.view_eight from the repository root.
"""

from collections import Counter, defaultdict
from fractions import Fraction
import json
from pathlib import Path

from experiments.surfaces.verify import det, load, pairs, require, sub, verify
from .gallery import triangles
from .identify import identify
from .verify import arrangement, check

HERE = Path(__file__).resolve().parent
REPORTS = (("eight-first.json", 11450969), ("eight-second.json", 15093349))
HULLS = {
    11450969: ("034", "047", "125", "156"),
    15093349: ("035", "037", "124", "246"),
}
REGULAR = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))


def projective_view(points, hull):
    """Certify the convex hull and map the mean of the other points to the origin."""
    origin, *others = (points[i] for i in hull)
    a, b, c = (sub(p, origin) for p in others)
    volume6 = det(a, b, c)
    require(volume6 != 0, "degenerate hull tetrahedron")

    def barycentric(p):
        x = sub(p, origin)
        u, v, w = det(x, b, c)/volume6, det(a, x, c)/volume6, det(a, b, x)/volume6
        return (1-u-v-w, u, v, w)

    weights = [barycentric(p) for p in points]
    require(all(min(row) >= 0 for row in weights), "vertex outside candidate hull")
    inside = [row for i, row in enumerate(weights) if i not in hull]
    require(len(inside) == 20 and all(min(row) > 0 for row in inside),
            "expected twenty strictly interior vertices")
    # Barycentric coordinates are affine, so the mean can be taken here.
    center = [sum(column)/len(inside) for column in zip(*inside)]
    require(min(center) > 0, "mean is not inside the tetrahedron")
    transformed = []
    for row in weights:
        scaled = [t/s for t, s in zip(row, center)]
        denominator = sum(scaled)
        require(denominator > 0, "projective denominator must be positive")
        transformed.append([sum(t*x for t, x in zip(scaled, axis))/denominator
                            for axis in zip(*REGULAR)])
    return transformed


def mesh(report, trial):
    """Keep the original coordinates and boundary cycles, orient triangles outward."""
    summary = check(report)
    require(summary["faces"] == 8 and summary["byGenus"] == {"3": 1},
            "expected one eight-plane surface of genus three")
    hit, = report["hits"]
    require(hit["trial"] == trial and report["seed"] == 2026122718, "wrong archived hit")
    planes, raw = hit["planes"], hit["faces"]
    labels = sorted(set().union(*raw.values()))
    lookup = {v: i for i, v in enumerate(labels)}
    intersections = arrangement(planes)
    points = []
    for label in labels:
        xyz, w = intersections[label]
        points.append([Fraction(x, w) for x in xyz])
    exact = [[str(x) for x in p] for p in points]
    surface = verify(dict(vertices=dict(zip(labels, exact)), faces=raw))
    require((surface["V"], surface["E"], surface["F"], surface["chi"]) == (24, 36, 8, -4)
            and surface["pairCounts"] == {"1": 20, "2": 8}
            and set(surface["arity"].values()) == {9}, "unexpected surface topology")
    require(all("".join(sorted(fs)) == v for v, fs in surface["incidence"].items()),
            "vertex labels disagree with their incident planes")

    faces = [[lookup[v] for v in raw[str(f)]] for f in range(8)]
    adjacent = defaultdict(list)
    pieces = []
    for f, cycle in enumerate(faces):
        for i, j in pairs(cycle):
            adjacent[tuple(sorted((i, j)))].append(f)
        oriented = [lookup[v] for v in surface["faces"][str(f)]]
        for tri in triangles(oriented, points, planes[f][:3]):
            pieces.append([f, *tri])

    # Original edges join distinct faces. The remaining triangle sides are
    # internal diagonals and must never be shown as polyhedron edges.
    require(len(adjacent) == 36 and all(len(set(fs)) == len(fs) == 2 for fs in adjacent.values()),
            "invalid boundary edge")
    edges = [[i, j, a, b] for (i, j), (a, b) in sorted(adjacent.items())]
    multiplicity = Counter((a, b) for i, j, a, b in edges)
    double_edges = [k for k, (_, _, a, b) in enumerate(edges) if multiplicity[a, b] == 2]
    directed = Counter(edge for _, *tri in pieces for edge in pairs(tri))
    require(len(pieces) == 56 and len(labels) - len(directed)//2 + len(pieces) == -4
            and all(n == directed[j, i] == 1 for (i, j), n in directed.items())
            and adjacent.keys() <= directed.keys(), "invalid oriented triangulation")

    matches = identify(report)["cases"][0]["hitToReference"]
    require(matches["mizhaev"] and not matches["rost-vigh"], "unexpected combinatorial type")
    hull = [lookup[v] for v in HULLS[trial]]
    balanced = projective_view(points, hull)
    return dict(id=trial, seed=report["seed"], planes=planes, labels=labels, faces=faces,
                points=[[float(x) for x in p] for p in points], exact=exact, triangles=pieces,
                hull=hull, balanced=[[float(x) for x in p] for p in balanced],
                reference=list(matches["mizhaev"][0]), edges=edges, doubleEdges=double_edges)


def models():
    return [mesh(load(HERE / filename), trial) for filename, trial in REPORTS]


def render(template):
    marker = "@@MODELS@@"
    require(template.count(marker) == 1, "expected exactly one model placeholder")
    data = json.dumps(models(), separators=(",", ":"), allow_nan=False)
    return template.replace(marker, data)


def main():
    page = render((HERE / "eight-viewer.html").read_text(encoding="utf-8"))
    dest = HERE.parents[1] / "docs" / "eight.html"
    dest.write_text(page, encoding="utf-8", newline="\n")
    print(dest, len(page.encode("utf-8")), "bytes")


if __name__ == "__main__":
    main()
