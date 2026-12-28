"""Two exact families attaining both curvature shares, including with size floors.

Run through replay.py. Standard library only, no new search. The 43
archived hits are audited separately by measure.py. This certificate depends
only on the two reference realizations, independently of any sample result.
"""

import json
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path

from experiments.surfaces.verify import (
    MODELS,
    cross,
    det,
    dot,
    load,
    pairs,
    sub,
    verify,
)

if not __debug__:
    raise RuntimeError("Run without -O")

HOME = Path(__file__).resolve().parent
S = Q(101, 100)
THRESHOLDS = (Q(21, 1000), Q(13, 200), Q(3, 200))
DIRECTIONS = ((1, 3, 7), (1, 5, 13))
PARAMS = {
    "mizhaev": (
        ("5", "8", "20", "24"),
        (Q(1), Q(1), Q(1)),
        (Q(3, 1492), Q(1, 219)),
        "2c06b8c498725e4eaa3fc239111db912e5074e8136dcded8e1e5aa1e816aadad",
    ),
    "rost-vigh": (
        ("1", "2", "3", "4"),
        (Q(7, 38), Q(14, 57), Q(2, 5)),
        (Q(79, 144400), Q(1073, 779760)),
        "a915d31a6078dcef17184bcd0f8378f351a8c318f6184fd30e6cd444e7b3584c",
    ),
}


def norm2(x):
    return dot(x, x)


def strict_inside(p, hull):
    p0, *pts = (p[v] for v in hull)
    a, b, c = (sub(q, p0) for q in pts)
    delta = det(a, b, c)
    assert delta
    weights = []
    for v in set(p) - set(hull):
        q = sub(p[v], p0)
        xyz = [det(q, b, c) / delta, det(a, q, c) / delta, det(a, b, q) / delta]
        weights.extend([*xyz, 1 - sum(xyz)])
    assert len(weights) == 80 and min(weights) > 0
    return min(weights)


def geometry(points, faces, hull):
    vertices = {v: list(map(str, p)) for v, p in points.items()}
    report = verify(dict(vertices=vertices, faces=faces), mode="broad")
    assert report["broad"] and report["genus"] == 3
    assert (report["V"], report["E"], report["F"]) == (24, 36, 8)
    assert set(report["valence"].values()) == {3}
    assert set(report["arity"].values()) == {9}
    assert report["pairCounts"] == {"1": 20, "2": 8}
    assert report["saddleSignsExact"]
    # Independent corner classification via oriented area vectors on input cycles.
    reflex = {}
    neighbors = {v: set() for v in points}
    areas2 = []
    edges2 = []
    for f, cycle in faces.items():
        area = tuple(
            map(sum, zip(*(cross(points[u], points[v]) for u, v in pairs(cycle))))
        )
        areas2.append(norm2(area) / 4)
        for j, v in enumerate(cycle):
            a, b = cycle[j - 1], cycle[(j + 1) % 9]
            neighbors[v].update((a, b))
            x, y = sub(points[a], points[v]), sub(points[b], points[v])
            turn = det(x, y, area)
            assert turn
            if turn > 0:
                assert v not in reflex
                reflex[v] = f
            edges2.append(norm2(x))
    assert set(reflex) == set(report["saddles"]) == set(points) - set(hull)
    assert all(
        len(adj) == 3 and det(*(sub(points[u], points[v]) for u in adj))
        for v, adj in neighbors.items()
    )
    diameter2 = max(norm2(sub(a, b)) for a, b in combinations(points.values(), 2))
    ratios2 = (
        min(edges2) / diameter2,
        min(areas2) / diameter2**2,
        Q(report["volume"]) ** 2 / diameter2**3,
    )
    tetra_edges2 = Counter(
        norm2(sub(points[a], points[b])) for a, b in combinations(hull, 2)
    )
    return dict(
        reflex=reflex,
        min_weight=strict_inside(points, hull),
        size_ratios_squared=ratios2,
        diameter_squared=diameter2,
        sorted_hull_edge_squares=sorted(tetra_edges2.elements()),
    )


def projections(points, gaps):
    results = []
    for d, gap in zip(DIRECTIONS, gaps):
        h = sorted(dot(d, p) for p in points.values())
        assert len(set(h)) == len(h) == 24
        coords = [(v - h[0]) / (h[-1] - h[0]) for v in h]
        assert min(y - x for x, y in zip(coords, coords[1:])) == gap
        results.append(dict(direction=d, min_gap=gap, normalized_positions=coords))
    assert gaps[0] != gaps[1]
    return results


def check(name):
    hull, scales, gaps, file_digest = PARAMS[name]
    source = MODELS / (name + ".json")
    assert (
        sha256(source.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == file_digest
    )
    model = load(source)
    raw = {v: tuple(map(Q, p)) for v, p in model["vertices"].items()}
    reference = geometry(raw, model["faces"], hull)
    points = {v: tuple(x * y for x, y in zip(p, scales)) for v, p in raw.items()}
    base = geometry(points, model["faces"], hull)
    assert base["reflex"] == reference["reflex"]
    assert base["min_weight"] == reference["min_weight"]
    # For 1 <= s <= S, singular values of diag(s,1,1) lie in [1,S].
    # Each numerator is nondecreasing. Diameter is at most S times the original.
    lower = [r / S ** (2 * k) for k, r in enumerate(base["size_ratios_squared"], 1)]
    assert all(r > q * q for r, q in zip(lower, THRESHOLDS))
    # Match the symbolic edge formula at both ends and one interior point.
    checks = []
    for s in (Q(1), (1 + S) / 2, S):
        pts = {v: (s * x, y, z) for v, (x, y, z) in points.items()}
        state = geometry(pts, model["faces"], hull)
        assert (
            base["reflex"] == state["reflex"]
            and base["min_weight"] == state["min_weight"]
        )
        assert all(r >= l for r, l in zip(state["size_ratios_squared"], lower))
        if name == "mizhaev":
            squares = [600**2, 600**2 * s * s] + [300**2 * (1 + s * s) + 468**2] * 4
        else:
            squares = [8] * 2 + [4 * (1 + s * s)] * 4
        assert state["sorted_hull_edge_squares"] == squares
        checks.append(dict(s=s, sizes2=state["size_ratios_squared"], hull2=squares))
    return dict(
        hull=hull,
        scaling=scales,
        reference=reference,
        base=base,
        uniform_size_lower_bounds_squared=lower,
        samples=checks,
        normalized_line_limits=projections(points, gaps),
    )


def main():
    result = dict(
        version="09.1.0",
        parameter=[1, S],
        thresholds=THRESHOLDS,
        controls={name: check(name) for name in PARAMS},
    )
    raw = json.dumps(result, indent=2, default=str, sort_keys=True) + "\n"
    target = HOME / "stretch.json"
    target.write_bytes(raw.encode("utf-8"))
    print("Both families checked", sha256(target.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
