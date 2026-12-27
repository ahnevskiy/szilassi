"""Reproduce the geometry tables and check the recorded probe medians.

Run python -B experiments/blind/results-06/reproduce.py from the project root.
The default is read-only. Use --output DIR to write tables to a new directory.
"""

import argparse
from collections import Counter
import csv
from fractions import Fraction as Q
import hashlib
import io
from itertools import combinations, permutations, product
import math
from pathlib import Path
from statistics import median
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from experiments.blind.identify import edges, identify, rename
from experiments.blind.verify import arrangement, check
from experiments.hull.check import hull, solve
from experiments.surfaces.verify import (
    MODELS, coordinates, cross, det, dot, load, require, sub, verify,
)


def model_for(hit, labels, permutation=None):
    """Reconstruct exact vertices, optionally in the reference face labelling."""
    intersections = arrangement(hit["planes"])
    vertices = {}
    for label in labels:
        key = rename(permutation, label) if permutation else label
        xyz, w = intersections[key]
        vertices[label] = [str(Q(c, w)) for c in xyz]
    return vertices


def measurements(points, corners, boundary):
    """Return squared width/diameter and squared longest/shortest edge ratios."""
    def length2(edge):
        a, b = edge
        v = sub(points[a], points[b])
        return dot(v, v)

    diameter2 = max(map(length2, combinations(points, 2)))
    vectors = [sub(points[a], points[b]) for a, b in combinations(corners, 2)]
    # Pairs sharing a vertex give face normals. Disjoint pairs give the
    # remaining three normals perpendicular to pairs of opposite edges.
    widths = []
    for a, b in combinations(vectors, 2):
        n = cross(a, b)
        projections = [dot(n, p) for p in points.values()]
        widths.append(Q((max(projections) - min(projections))**2, dot(n, n) * diameter2))
    lengths = [length2(e) for e in boundary]
    return min(widths), Q(max(lengths), min(lengths))


def normalize(points, ordered, labels, others, faces, volume_fraction):
    """Return the ten non-corner rows in a specified hull correspondence."""
    base, *rest = ordered
    columns = [sub(points[v], points[base]) for v in rest]
    regular = [v for v in product((-1, 1), repeat=3) if math.prod(v) == 1]
    bary, vertices = {}, {}
    for v in labels:
        xyz = solve(columns, sub(points[v], points[base]))
        row = (1 - sum(xyz), *xyz)
        require(min(row) >= 0, "vertex outside hull")
        bary[v] = row
        vertices[v] = [str(dot4(row, axis)) for axis in zip(*regular)]
    cert = verify(dict(vertices=vertices, faces=faces), mode="strict")
    require(cert["genus"] == 1 and Q(cert["volume"]) * Q(3, 8) == volume_fraction,
            "normalization changed genus or occupied fraction")
    return [bary[v] for v in others]


def dot4(row, axis):
    return sum(x * y for x, y in zip(row, axis))


def signature(rows):
    """Canonical unordered vertex set under all 24 tetrahedron permutations."""
    return min(sorted(tuple(row[i] for i in perm) for row in rows)
               for perm in permutations(range(4)))


def squared_rms(a, b):
    # For barycentric differences of sum zero, the squared Euclidean norm
    # in units of the regular tetrahedron's edge is half the sum of squares.
    return sum((x - y)**2 for p, q in zip(a, b) for x, y in zip(p, q)) / (2 * len(a))


def pilot():
    path = HERE.parent / "seven.json"
    require(hashlib.sha256(path.read_bytes()).hexdigest() ==
            "3abc932f53dcf6712029eaa40e9df002e949ce5d08c130fc7fbd76376f1dc4ad",
            "unexpected seven-plane input")
    report, reference = load(path), load(MODELS / "szilassi.json")
    matching = identify(report)
    require(matching["hits"] == matching["matches"] == 47, "unexpected pilot")
    faces, labels = reference["faces"], sorted(reference["vertices"])
    corners = sorted(hull(coordinates(reference)[0]))
    others = sorted(set(labels) - set(corners))
    boundary = set().union(*(edges(c) for c in faces.values()))
    autos = [p for p in permutations("0123456") if all(
        edges([rename(p, v) for v in c]) == edges(faces[p[int(f)]]) for f, c in faces.items())]
    require((len(autos), len(others), len(boundary)) == (42, 10, 21), "wrong reference")
    models = {h["trial"]: model_for(h, labels, m["referenceToHit"])
              for h, m in zip(report["hits"], matching["cases"], strict=True)}
    models["ref"] = reference["vertices"]
    variants, signatures, volumes, widths = {}, set(), {}, {}
    rows = [["trial", "width_pct", "width_ratio_squared", "edge_ratio_squared",
             "short_edge_at_longest_360_mm", "fill_pct", "fill_fraction"]]
    for trial, vertices in models.items():
        model = dict(vertices=vertices, faces=faces)
        points, scale = coordinates(model)
        extreme = sorted(hull(points))
        require(len(extreme) == 4, "expected a tetrahedral hull")
        base, *rest = [points[v] for v in extreme]
        six_volume = abs(det(*(sub(p, base) for p in rest)))
        fill = Q(verify(model, mode="strict")["volume"]) * (6 * scale**3) / six_volume
        width2, ratio2 = measurements(points, extreme, boundary)
        widths[trial], volumes[trial] = width2, fill
        rows.append([trial, f"{100 * math.sqrt(width2):.6f}", width2, ratio2,
                     f"{360 / math.sqrt(ratio2):.6f}", f"{100 * float(fill):.6f}", fill])
        variants[trial] = []
        for p in autos:
            if sorted(rename(p, v) for v in corners) == extreme:
                mapped = {v: points[rename(p, v)] for v in labels}
                variants[trial].append(normalize(mapped, corners, labels, others, faces, fill))
        require(len(variants[trial]) == 2, "wrong number of hull correspondences")
        signatures.add(tuple(signature(variants[trial][0])))
    require(len(signatures) == len(set(volumes.values())) == 48, "affine collision")
    require(volumes["ref"] == Q(562, 1215) and widths["ref"] == Q(9, 25), "wrong reference")
    require([sum(w < Q(1, d) for w in widths.values()) for d in (400, 100)] == [16, 30],
            "wrong width histogram")
    trials = [t for t in variants if t != "ref"]
    distances = sorted((min(squared_rms(variants[a][0], v) for v in variants[b]), a, b)
                       for a, b in combinations(trials, 2))
    require(len(distances) == 1081, "wrong pair count")
    pairs = [["first_trial", "second_trial", "rms_pct_of_edge"]]
    pairs.extend([a, b, f"{100 * math.sqrt(d):.6f}"] for d, a, b in distances)
    return rows, pairs


def eight(replay_first_rost):
    report = load(HERE / "eight-582400000.json")
    summary = check(report)
    require((report["seed"], report["faces"], report["bound"], report["genus"],
             report["start"], report["trials"]) == (2026122718, 8, 64, -1, 10001, 582400000)
            and report["counts"] == dict(degenerate=988793, empty=581411179, found=28)
            and summary["byGenus"] == {"3": 28}, "wrong snapshot")
    rows = [["trial", "genus", "mizhaev_v2_maps", "rost_vigh_maps", "double_edge_face_pairs"]]
    counts = Counter()
    for hit, case in zip(report["hits"], identify(report)["cases"], strict=True):
        matches = case["hitToReference"]
        m, r = len(matches["mizhaev"]), len(matches["rost-vigh"])
        counts[m, r] += 1
        faces = {k: edges(c) for k, c in hit["faces"].items()}
        double = [a + b for a, b in combinations(sorted(faces), 2) if len(faces[a] & faces[b]) == 2]
        require(len(double) == 8 and all(len(e) == 9 for e in faces.values()), "wrong contacts")
        require(Counter("".join(double)) == {f: 2 for f in faces}, "wrong double-edge degrees")
        component = {"0"}
        while True:
            expanded = component.union(*(set(e) for e in double if component.intersection(e)))
            if expanded == component:
                break
            component = expanded
        require(len(component) == (8 if m else 4), "unexpected double-edge cycles")
        if hit["trial"] == 31670895:
            labels = sorted(set().union(*hit["faces"].values()))
            points, _ = coordinates(dict(vertices=model_for(hit, labels), faces=hit["faces"]))
            require(sorted(hull(points)) == ["016", "017", "235", "345"], "wrong hull")
            if replay_first_rost:
                from experiments.blind.oracle import solve as enumerate_surfaces
                require(enumerate_surfaces(hit["planes"], -1) == {tuple(labels)},
                        "independent replay of trial 31670895 differs")
                print("Independent enumeration: one solution on trial 31670895")
        rows.append([hit["trial"], 3, m, r, " ".join(double)])
    require(counts == {(4, 0): 16, (0, 8): 12}, "wrong 8-plane classification")
    return rows


def probes():
    for size in (100, 500):
        data = load(HERE / f"probe-gpu-{size}k.json")
        runs = data["runs"]
        cpu = median(r["CPU_NS"] for r in runs)
        gpu = median(r["GPU_Go_NS"] for r in runs)
        require(len(runs) == 7 and data["mismatches"] == 0
                and (cpu, gpu) == (data["mediansNS"]["cpu"], data["mediansNS"]["gpuGo"])
                and math.isclose(cpu / gpu, data["speedup"]), "GPU probe mismatch")
        print(f"{size}k GPU probe: {cpu / 1e6:.2f} -> {gpu / 1e6:.2f} ms, {cpu / gpu:.2f}x")
    data = load(HERE / "probe-check.json")
    times = [r["times"] for r in data["runs"] if not r["warmup"]]
    require(len(times) == 7 and not data["byModelMismatches"], "wrong validation probe")
    for name in data["variants"]:
        elapsed = median(run[name] for run in times)
        require(elapsed == data["medians"][name]["sec"], "wrong validation median")
        print(f"{name}: {elapsed:.3f} s")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write tables into a new directory")
    parser.add_argument("--oracle", action="store_true",
                        help="also enumerate every solution on trial 31670895 (slow)")
    args = parser.parse_args()
    probes()
    seven, pairs = pilot()
    tables = {"seven.csv": seven, "pairs.csv": pairs, "eight.csv": eight(args.oracle)}
    if args.output:
        args.output.mkdir()
    for name, rows in tables.items():
        text = io.StringIO()
        csv.writer(text, lineterminator="\n").writerows(rows)
        if args.output:
            (args.output / name).write_text(text.getvalue(), encoding="utf-8", newline="\n")
        else:
            require((HERE / name).read_text(encoding="utf-8") == text.getvalue(), f"{name} differs")
        print(f"{name}: {len(rows) - 1} rows")


if __name__ == "__main__":
    main()
