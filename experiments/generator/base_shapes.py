"""Compare face 0 up to similarity, then check all seven faces of each saved hit.

Run python -B -m experiments.generator.base_shapes [--verify] from the repo root.
Catalogue rows contain (one-based trial, six XY pairs flattened, six tilt indices).
The hand-built tiny control has index 0. No external files or packages are needed.
"""

import argparse
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

from experiments.hull.check import reconstruct
from experiments.surfaces.verify import MODELS, coordinates, load, require, turn, verify

HERE = Path(__file__).resolve().parent
TEMPLATE = load(MODELS / "szilassi.json")
ORDER = [tuple((i + step * j) % 6 for j in range(6))
         for i in range(6) for step in (1, -1)]
PAIRS = list(combinations(range(6), 2))


def shape(q, scale_free=True):
    """Exact squared distances, allowing either direction and any starting corner."""
    d = [[(x-u)**2 + (y-v)**2 for u, v in q] for x, y in q]
    unit = gcd(*(d[i][j] for i, j in PAIRS)) if scale_free else 1
    return min(tuple(d[o[i]][o[j]] // unit for i, j in PAIRS) for o in ORDER)


def hull(q):
    def chain(points):
        result = []
        for p in points:
            while len(result) > 1 and turn(result[-2], result[-1], p) <= 0:
                result.pop()
            result.append(p)
        return result[:-1]
    points = sorted(q)
    return chain(points) + chain(reversed(points))


def area2(q):
    return sum(q[i-1][0]*y - q[i-1][1]*x for i, (x, y) in enumerate(q))


def profile(q):
    winding = area2(q)
    require(winding != 0, "zero area")
    turns = [turn(q[i-1], q[i], q[(i+1) % 6]) for i in range(6)]
    require(all(turns), "straight corner")
    cuts = [i for i, t in enumerate(turns) if t*winding < 0]
    n = len(cuts)
    require(n <= 2 and (n != 2 or cuts[1]-cuts[0] == 3), f"unexpected cuts {cuts}")
    require(len(hull(q)) == (6, 5, 3)[n], "unexpected planar hull")
    return n


def lift(q, k, levels):
    # Odd grids use consecutive integer indices, even grids use only odd ones.
    step = Fraction(12, levels // 2 if levels % 2 else levels - 1)
    t, d = step.numerator, step.denominator
    planes = [[0, 0, 1, 0]]
    for i, (x, y) in enumerate(q):
        u, v = q[i-1]
        a, b = y-v, u-x
        planes.append([6*d*a, 6*d*b, t*k[i]*max(abs(a), abs(b)), 6*d*(a*x+b*y)])
    return planes


def all_faces(q, k, levels, strict=False):
    planes = lift(q, k, levels)
    model = reconstruct(dict(contour=list(map(list, q)), planes=planes), TEMPLATE)
    if strict:
        cert = verify(model, mode="strict")
        require(cert["strict"] and cert["genus"] == 1 and cert["pairCounts"] == {"1": 21},
                "not a strict torus")
    xyz, _ = coordinates(model)
    roles = []
    for i, plane in enumerate(planes):
        # Dropping any coordinate with a nonzero normal component maps this
        # plane affinely and bijectively to XY. We only measure turns/hulls here.
        axis = next(j for j in range(3) if plane[j])
        cycle = model["faces"][str(i)]
        xy = [(xyz[v][axis-2], xyz[v][axis-1]) for v in cycle]
        roles.append(profile(xy))
    require(sorted(roles) == [0, 1, 1, 1, 1, 2, 2], f"unexpected face types {roles}")
    f = roles.index(0)
    ring = model["faces"][str(f)]
    adjacent = []
    for i, v in enumerate(ring):
        other, = (set(v) & set(ring[i-1])) - {str(f)}
        adjacent.append(int(other))
    double = [j for j, a in enumerate(adjacent) if roles[a] == 2]
    require(len(double) == 2 and double[1]-double[0] == 3, "double cuts on non-opposite edges")
    return tuple(roles)


def records():
    seen = set()
    for group in load(HERE / "base-catalog.json"):
        source, seed, grid, levels = (group[k] for k in ("source", "seed", "grid", "levels"))
        for index, flat, k in group["rows"]:
            key = source, seed, grid, levels, index
            require(key not in seen, f"duplicate record {key}")
            seen.add(key)
            require(len(flat) == 12 and len(k) == 6 and all(type(v) is int and 0 <= v < grid for v in flat),
                    f"invalid contour {key}")
            require(all(type(v) is int and abs(v) <= levels//2 for v in k) if levels % 2 else
                    all(type(v) is int and v % 2 and abs(v) < levels for v in k), f"invalid tilts {key}")
            yield key, tuple(zip(flat[::2], flat[1::2])), k
    for prefix in ("pilot-", ""):
        seed = int(load(HERE / (prefix+"summary.json"))["seed"])
        for s in load(HERE / (prefix+"solutions.json")):
            if s["series"] in ("A", "B"):
                yield (s["series"], seed, None, 25, s["index"]), tuple(map(tuple, s["contour"])), s["tilts"]


def analyze(strict=False):
    totals, roles, distinct, congruent = {}, Counter(), {}, set()
    smallest = (Fraction(2), None)
    for key, q, k in records():
        source, seed, grid, levels, index = key
        try:
            kind = profile(q)
            full = all_faces(q, k, levels, strict)
            require(full[0] == kind, "different base")
        except ValueError as exc:
            raise ValueError(f"{key}: {exc}") from exc
        roles[full] += 1
        sig = shape(q)
        congruent.add(shape(q, scale_free=False))
        distinct.setdefault(sig, q)
        sections = ["all", source]
        if source not in ("A", "B", "tiny"):
            sections.append("random")
            ratio = Fraction(abs(area2(q)), area2(hull(q)))
            if ratio < smallest[0]:
                smallest = ratio, list(key)
        if source == "standard" and seed == 0:
            sections.append("billion")
            if index <= 100_000_000:
                sections.append("100m")
        for group in sections:
            values = totals.setdefault(group, [Counter(), {}])
            values[0][kind] += 1
            values[1][sig] = kind
    summary = {}
    for group, (counts, forms) in totals.items():
        by_type = Counter(forms.values())
        summary[group] = dict(hits=sum(counts.values()), forms=len(forms),
                              hitsByCuts=[counts[i] for i in range(3)],
                              formsByCuts=[by_type[i] for i in range(3)])
    return dict(groups=summary, congruenceClasses=len(congruent), similarityClasses=len(distinct),
                faceProfiles={"".join(map(str, k)): v for k, v in sorted(roles.items())},
                minimumFill=dict(ratio=str(smallest[0]), record=smallest[1]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="also verify each torus with rational arithmetic")
    args = parser.parse_args()
    print(json.dumps(analyze(args.verify), indent=2))
