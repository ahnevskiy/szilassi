"""Exact supporting functions, convex combinations and octant witnesses.

Run from repository root with python -B -m experiments.hull.check.
"""

import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

from experiments.surfaces.verify import load, verify

HERE = Path(__file__).resolve().parent
MODELS = HERE.parent / "surfaces" / "models"


def diff(p, q):
    return tuple(a - b for a, b in zip(p, q))


def cross(u, v):
    a, b, c = u
    x, y, z = v
    return (b * z - c * y, c * x - a * z, a * y - b * x)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]


def solve(columns, target):
    """Cramer's rule with columns given as integer triples."""
    a, b, c = columns
    det = dot(a, cross(b, c))
    if not det:
        return None
    return [
        Q(dot(target, normal), det)
        for normal in (cross(b, c), cross(c, a), cross(a, b))
    ]


def reconstruct(sample, template):
    coords = {}
    for label in template["vertices"]:
        rows = [sample["planes"][int(i)] for i in label]
        a, b, c, rhs = zip(*rows)
        point = solve((a, b, c), rhs)
        if point is None or any(dot(r, point) != r[3] for r in rows):
            raise ValueError(f"Bad intersection {label}")
        coords[label] = list(map(str, point))
    start = "012 023 034 045 056 016".split()
    if [list(map(int, coords[v][:2])) for v in start] != sample["contour"]:
        raise ValueError("Inconsistent contour")
    return dict(vertices=coords, faces=template["faces"])


def hull(points):
    """No prescribed hull or bound on its size. Points have a common scale."""
    normals = defaultdict(set)
    for i, j, k in combinations(points, 3):
        n = cross(diff(points[j], points[i]), diff(points[k], points[i]))
        g = math.gcd(*n)
        if not g:
            continue
        d = dot(n, points[i])
        zero, side = [], 0
        for v, p in points.items():
            s = dot(n, p) - d
            if s == 0:
                zero.append(v)
            elif s * side < 0:
                break
            else:
                side = 1 if s > 0 else -1
        else:
            if not side:
                raise ValueError("Not full dimensional")
            outward = tuple(-side * x // g for x in n)
            for v in zero:
                normals[v].add(outward)
    supports = {}
    for v, rows in normals.items():
        # A sum of outward facet normals is strict precisely when
        # their intersection with the hull is the single point v.
        n = tuple(map(sum, zip(*rows)))
        if all(dot(n, p) < dot(n, points[v]) for w, p in points.items() if w != v):
            supports[v] = n
    if len(supports) < 4:
        raise ValueError("Incomplete hull")
    return supports


def combination(points, supports, v):
    for four in combinations(supports, 4):
        base = points[four[0]]
        weights = solve(
            [diff(points[u], base) for u in four[1:]], diff(points[v], base)
        )
        if weights is None or min(weights) < 0 or sum(weights) > 1:
            continue
        return {u: str(t) for u, t in zip(four, [1 - sum(weights), *weights]) if t}
    raise ValueError(f"Missing convex certificate for {v}")


def check_model(model, mode="broad", *, prune=False):
    report = verify(model, mode=mode)
    rational = {v: tuple(map(Q, p)) for v, p in model["vertices"].items()}
    common = math.lcm(*(x.denominator for p in rational.values() for x in p))
    points = {v: tuple(int(x * common) for x in p) for v, p in rational.items()}
    reflex = {row["vertex"] for row in report["cuts"]}
    candidates = {v: p for v, p in points.items() if not prune or v not in reflex}
    supports = hull(candidates)
    if any(
        dot(n, p) >= dot(n, points[v])
        for v, n in supports.items()
        for w, p in points.items()
        if w != v
    ):
        raise ValueError("Support not strict on the full vertex set")
    if len(reflex) != len(report["cuts"]) or set(supports) & reflex:
        raise ValueError("Invalid trivalent corner bound")
    neighbors = defaultdict(set)
    for cycle in model["faces"].values():
        for u, v in zip(cycle, cycle[1:] + cycle[:1]):
            neighbors[u].add(v)
            neighbors[v].add(u)
    checks = {}
    for v in points:
        if v in supports:
            continue
        adjacent = sorted(neighbors[v])
        if len(adjacent) != 3:
            raise ValueError("This experiment requires three neighbours")
        axes = [diff(points[w], points[v]) for w in adjacent]
        coeff = {w: solve(axes, diff(points[w], points[v])) for w in points if w != v}
        if any(c is None for c in coeff.values()):
            raise ValueError("Dependent vertex directions")
        witnesses = {w: list(map(str, c)) for w, c in coeff.items() if max(c) <= 0}
        checks[v] = dict(
            positive=v not in reflex,
            neighbors=adjacent,
            witnesses=witnesses,
            weights=combination(points, supports, v),
        )
        if not witnesses:
            checks[v]["positiveCoordinate"] = {
                w: next([i, str(x)] for i, x in enumerate(c) if x > 0)
                for w, c in coeff.items()
            }
    return dict(
        H=len(supports),
        V=len(points),
        R=len(report["cuts"]),
        supports=supports,
        nonextreme=checks,
    )


def metrics(data):
    rows = data["nonextreme"].values()
    return (
        data["H"],
        data["V"] - data["R"],
        sum(r["positive"] for r in rows),
        sum(r["positive"] and not r["witnesses"] for r in rows),
    )


def run():
    reference = {p.stem: check_model(load(p)) for p in sorted(MODELS.glob("*.json"))}
    template = load(MODELS / "szilassi.json")
    samples = json.loads(
        (HERE.parent / "generator" / "solutions.json").read_text("utf8")
    )
    cache, results, flags = {}, defaultdict(Counter), {}
    for row in samples:
        key = tuple(map(tuple, row["planes"]))
        if key not in cache:
            model = reconstruct(row, template)
            cache[key] = check_model(model, "strict")
        data = cache[key]
        group = metrics(data)
        results[row["series"]][group] += 1
        if data["H"] >= 5 or group[-1] or row["series"] == "C":
            flags[f"{row['series']}:{row['index']}"] = data
    return dict(
        reference=reference,
        distinct=len(cache),
        count=len(samples),
        series={
            k: [
                dict(H=h, upper=upper, positiveNonextreme=p, failures=bad, count=count)
                for (h, upper, p, bad), count in sorted(v.items())
            ]
            for k, v in results.items()
        },
        selected=flags,
    )


if __name__ == "__main__":
    import sys

    out = run()
    path = HERE / "results.json"
    raw = json.dumps(out, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    if sys.argv[1:] == ["--write"]:
        path.write_text(raw, encoding="utf8")
    elif raw != path.read_text("utf8"):
        raise SystemExit("Results differ")
    print(
        "Rechecked",
        out["count"],
        "entries and",
        out["distinct"],
        "distinct plane lists.",
    )
    print(out["series"])
    print({k: metrics(v) for k, v in out["reference"].items()})
