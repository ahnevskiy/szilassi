"""A flat limit with a quadratic gap in volume-normalized curvature.

Run python -B -m experiments.evolution.flat from the repository root.
The projective transformation is applied only to the reference polyhedron.
The limit is used for bounds, never passed off as an embedded polyhedron.
"""

import json
import math
from fractions import Fraction as Q
from itertools import combinations

from experiments.surfaces.verify import (
    MODELS,
    det,
    dot,
    load,
    pairs,
    require,
    sub,
    verify,
)

from .concentration import concentration

A, B, C, D = HULL = ("124", "145", "235", "256")
P, R, T = "012", "023", "016"
W, S, U = "045", "056", "034"
MAX_T = Q(1, 10)
D2_LIMIT = Q(65, 16)
H_LIMIT = 6 * math.pi + 2 * math.atan(11 / 17)


def weights(point):
    """Barycentric coordinates in the *original* tetrahedron A, B, C, D."""
    x, y, z = map(Q, point)
    return (
        (z + 6) / 18 + y / 9,
        (z + 6) / 18 - y / 9,
        (3 - z) / 18 + x / 12,
        (3 - z) / 18 - x / 12,
    )


def position(row, t):
    """The diagonal projectivity (1, t^3, 1, 1), then the moving tetrahedron."""
    a, b, c, d = row
    if b == 1:  # Remove the common factor t^3 before taking the limit.
        return (Q(1), Q(-1), -t)
    u = t**3 * b
    denom = a + u + c + d
    return ((3 * a / 4 + u + d) / denom, (a - u) / denom, -t * u / denom)


def square(p, q):
    v = sub(p, q)
    return dot(v, v)


def edges(faces):
    return {tuple(sorted(edge)) for face in faces.values() for edge in pairs(face)}


def area_xy(points, face):
    """Signed area of the projected cycle, including nonsimple limit cycles."""
    return (
        sum(points[u][0] * points[v][1] - points[u][1] * points[v][0] for u, v in pairs(face)) / 2
    )


def check_limit(reference):
    model = verify(reference, mode="strict")
    raw = {v: tuple(map(Q, p)) for v, p in reference["vertices"].items()}
    rows = {v: weights(p) for v, p in raw.items()}
    for v, row in rows.items():
        require(min(row) >= 0 and sum(row) == 1, f"{v} outside source tetrahedron")
        rebuilt = tuple(sum(w * raw[k][i] for w, k in zip(row, HULL)) for i in range(3))
        require(rebuilt == raw[v], f"{v} barycentric coordinates")
    require(max(row[1] for v, row in rows.items() if v != B) == Q(2, 3), "weight bound")
    require({A, B, C, D, P, W} == set(raw) - set(model["saddles"]), "positive vertices")
    faces = model["faces"]
    e = edges(faces)
    z = {v: position(row, Q(0)) for v, row in rows.items()}
    dia2 = max(square(p, q) for p, q in combinations(z.values(), 2))
    edge2 = min(square(z[u], z[v]) for u, v in e)
    area = {f: abs(area_xy(z, face)) for f, face in faces.items()}
    require(dia2 == D2_LIMIT == square(z[A], z[B]), "limiting diameter")
    require(edge2 == Q(1, 144), "limiting shortest edge")
    require(min(area.values()) == area["6"] == Q(903, 8320), "limiting minimum area")
    require(max(dot(p, p) for p in z.values()) <= 2, "planar norms")

    # Exact zero-defect certificates in the plane. The second star strictly
    # surrounds its center, while the first has two antipodal directions.
    def neighbors(v):
        return {p if q == v else q for p, q in e if v in (p, q)}

    require(neighbors(P) == {A, R, T} and neighbors(W) == {B, U, S}, "stars")
    require(
        all(4 * x + 5 * y == 0 for x, y in zip(sub(z[T], z[P]), sub(z[A], z[P]))),
        "antipodal rays at P",
    )
    require(
        all(
            5 * x + 5 * y + 8 * w == 0
            for x, y, w in zip(sub(z[B], z[W]), sub(z[S], z[W]), sub(z[U], z[W]))
        ),
        "positive combination at W",
    )
    require(
        z[S] == (Q(1, 2), 0, 0) and z[U] == (Q(3, 4), Q(5, 8), 0) and z[W] == (Q(3, 4), 0, 0),
        "planar right angle at W",
    )
    require(all(z[u][1] < z[A][1] for u in neighbors(A)), "A stays strictly exposed")

    # V(t)/t has this exact limit because only B has nonzero first-order z.
    lifted = {v: (x, y, -int(v == B)) for v, (x, y, _) in z.items()}
    volume_coefficient = (
        abs(
            sum(
                det(lifted[face[0]], lifted[u], lifted[v])
                for face in faces.values()
                for u, v in pairs(face)
            )
        )
        / 6
    )
    require(volume_coefficient == Q(1, 12), "volume coefficient")

    # For 0 < t <= 1/10 the displacement in XY is <= 2 * D_0 * t^3 < 5 t^3.
    # Each XY norm is <= sqrt(2), by convexity. A cycle has six sides.
    upper_d = Q(21, 10)
    lower_length = Q(1, 12) - 10 * MAX_T**3
    lower_area = area["6"] - 45 * MAX_T**3
    require(dia2 + MAX_T**2 < upper_d**2 and 4 * dia2 < 25, "uniform diameter")
    require(lower_length / upper_d > Q(1, 50), "uniform length")
    require(lower_area / upper_d**2 > Q(1, 100), "uniform area")
    return {
        "limit": {
            "points": {v: list(map(str, z[v])) for v in sorted(z)},
            "diameterSquared": str(dia2),
            "minEdgeSquared": str(edge2),
            "projectedAreas": {k: str(v) for k, v in area.items()},
            "volumeOverT": str(volume_coefficient),
            "hullDefectSumApprox": H_LIMIT,
            "gapOverNormalizedVolumeSquaredApprox": 288 * float(dia2) ** 3 / H_LIMIT,
        },
        "uniform": {
            "tMax": str(MAX_T),
            "minEdgeOverDLower": str(lower_length / upper_d),
            "minAreaOverD2Lower": str(lower_area / upper_d**2),
        },
    }


def sample(reference, t):
    """Exact geometry; angles and decimal summaries are diagnostic only."""
    require(isinstance(t, Q) and 0 < t <= MAX_T, "expected rational 0 < t <= 1/10")
    faces = reference["faces"]
    points = {v: position(weights(p), t) for v, p in reference["vertices"].items()}
    report = verify(
        {"faces": faces, "vertices": {v: list(map(str, p)) for v, p in points.items()}},
        mode="strict",
    )
    require(report["genus"] == 1 and report["strict"], "not a strict torus")
    require({A, B, C, D, P, W} == set(points) - set(report["saddles"]), "wrong signs")
    d2 = max(square(p, q) for p, q in combinations(points.values(), 2))
    edge2 = min(square(points[u], points[v]) for u, v in edges(faces))
    area = min(abs(area_xy(points, face)) for face in faces.values())
    require(d2 == D2_LIMIT + t * t, "diameter")
    require(2500 * edge2 > d2 and 100 * area > d2, "thresholds")
    (lo, hi), volume = concentration(points, faces)
    if t == MAX_T:
        require(Q("0.99874251433") < lo <= hi < Q("0.99874251434"), "weak thresholds")
    k = report["defects"]
    h = math.fsum(k[v] for v in HULL)
    residual = k[P] + k[W]
    gap = residual / (h + residual)
    vol = Q(report["volume"])
    require(0 < vol == volume <= t / 6, "volume versus tetrahedron")
    nu = float(vol) / float(d2) ** 1.5
    return {
        "t": str(t),
        "volume": str(vol),
        "diameterSquared": str(d2),
        "minEdgeSquared": str(edge2),
        "minProjectedArea": str(area),
        "CInterval": [str(lo), str(hi)],
        "approx": {
            "V/D^3": nu,
            "C": 1 - gap,
            "K012": k[P],
            "K045": k[W],
            "(1-C)/(V/D^3)^2": gap / nu**2,
        },
    }


def certificate():
    ref = load(MODELS / "szilassi.json")
    result = check_limit(ref)
    result["samples"] = [sample(ref, Q(1, 10**k)) for k in range(1, 5)]
    return result


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, allow_nan=False))
