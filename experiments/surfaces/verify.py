"""Verify rational polygonal surfaces with distinct face planes.

Only the displayed angles and defects are floating point. The input cycles
may have either orientation. The result gives coherent outward cycles.
"""

import argparse
import json
import math
import re
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

MODELS = Path(__file__).with_name("models")
EXAMPLES = ("tetrahedron", "szilassi", "mizhaev", "rost-vigh")
ZERO = (0, 0, 0)


class Invalid(ValueError):
    """The input is malformed or fails a geometric/topological check."""


def require(ok, message):
    if not ok:
        raise Invalid(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate JSON key {key}")
        result[key] = value
    return result


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    x, y, z = a
    u, v, w = b
    return y*w - z*v, z*u - x*w, x*v - y*u


def det(a, b, c):
    return dot(a, cross(b, c))


def pairs(cycle):
    return zip(cycle, cycle[1:] + cycle[:1])


def coordinates(model):
    require(isinstance(model, dict), "expected a model object")
    for field in ("vertices", "faces"):
        data = model.get(field)
        require(isinstance(data, dict) and len(data) >= 4, f"invalid {field}")
        require(all(type(k) is str and k for k in data), f"invalid {field} labels")
    points = {}
    for label, row in model["vertices"].items():
        require(isinstance(row, list) and len(row) == 3 and
                all(type(c) is int or (type(c) is str and re.fullmatch(r"[+-]?[0-9]+(/[1-9][0-9]*)?", c))
                    for c in row), f"{label}: use exact coordinates")
        try:
            points[label] = tuple(Q(c) for c in row)
        except (ValueError, ZeroDivisionError) as err:
            raise Invalid(f"{label}: invalid rational coordinate") from err
    require(len(set(points.values())) == len(points), "coincident vertices")
    # Use one integer lattice for all orientation and plane predicates.
    scale = math.lcm(*(x.denominator for p in points.values() for x in p))
    return {k: tuple(int(x*scale) for x in p) for k, p in points.items()}, scale


def turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def overlaps(a, b, c, d):
    for i in range(2):
        if max(min(a[i], b[i]), min(c[i], d[i])) > min(max(a[i], b[i]), max(c[i], d[i])):
            return False
    return turn(a, b, c)*turn(a, b, d) <= 0 and turn(c, d, a)*turn(c, d, b) <= 0


def face_plane(label, cycle, points):
    require(isinstance(cycle, list) and len(cycle) >= 3 and
            all(type(v) is str and v in points for v in cycle), f"{label}: invalid vertex list")
    require(len(set(cycle)) == len(cycle), f"{label}: repeated vertex")
    polygon = [points[v] for v in cycle]
    a, b, c = polygon[:3]
    normal = cross(sub(b, a), sub(c, a))
    require(normal != ZERO, f"{label}: consecutive collinear vertices")
    d = dot(a, normal)
    require(all(dot(p, normal) == d for p in polygon), f"{label}: nonplanar face")
    axis = next(i for i, t in enumerate(normal) if t)
    xy = [(p[axis-2], p[axis-1]) for p in polygon]
    require(all(turn(xy[i-2], xy[i-1], xy[i]) for i in range(len(xy))),
            f"{label}: consecutive collinear vertices")
    segments = list(pairs(xy))
    for i, j in combinations(range(len(xy)), 2):
        if j-i not in (1, len(xy)-1):
            require(not overlaps(*segments[i], *segments[j]),
                    f"{label}: nonadjacent sides {i} and {j} meet")
    area = sum(x*v - y*u for (x, y), (u, v) in segments)
    require(area, f"{label}: zero area")
    divisor = math.gcd(*normal)
    if area*normal[axis] < 0:
        divisor = -divisor
    return tuple(t//divisor for t in normal), d//divisor


def connected(graph):
    reached = set()
    todo = [next(iter(graph))]
    while todo:
        node = todo.pop()
        if node not in reached:
            reached.add(node)
            todo.extend(graph[node])
    return len(reached) == len(graph)


def topology(faces, points):
    edges = defaultdict(list)
    links = {v: defaultdict(set) for v in points}
    incidence = {v: [] for v in points}
    for f, cycle in faces.items():
        for i, (v, w) in enumerate(pairs(cycle)):
            edges[tuple(sorted((v, w)))].append((f, v, w))
            incidence[v].append(f)
            u = cycle[i-1]
            links[v][u].add(w)
            links[v][w].add(u)
    dual = {f: [] for f in faces}
    by_pair = defaultdict(list)
    for edge, sides in edges.items():
        require(len(sides) == 2, f"edge {edge}: expected two incident faces, got {len(sides)}")
        (f, u, _), (g, v, _) = sides
        ratio = -1 if u == v else 1
        dual[f].append((g, ratio))
        dual[g].append((f, ratio))
        by_pair[frozenset((f, g))].append(edge)
    for v, link in links.items():
        require(len(link) >= 3 and all(len(n) == 2 for n in link.values()) and connected(link),
                f"{v}: vertex link is not a single cycle")
    first = next(iter(faces))
    signs, stack = {first: 1}, [first]
    while stack:
        f = stack.pop()
        for g, ratio in dual[f]:
            if g not in signs:
                signs[g] = signs[f]*ratio
                stack.append(g)
            require(signs[g] == signs[f]*ratio, f"faces {f}, {g}: nonorientable gluing")
    require(len(signs) == len(faces), "disconnected surface")
    return edges, by_pair, incidence, signs


def merged(intervals):
    result = []
    for lo, hi in sorted(intervals):
        if result and lo <= result[-1][1]:
            result[-1] = (result[-1][0], max(result[-1][1], hi))
        else:
            result.append((lo, hi))
    return result


def section(cycle, points, plane, axis):
    """Closed intervals on the common line, including isolated contacts.

    On the polygon's plane, the chosen coordinate and the other plane's
    signed linear form give independent coordinates (t,s). Scan s=0 using
    the half-open parity rule, adding every boundary point on that line.
    """
    n, d = plane
    ts = [(points[v][axis], dot(n, points[v])-d) for v in cycle]
    cuts, closed = [], []
    for (a, u), (b, v) in pairs(ts):
        if u == 0:
            closed.append((a, a))
            if v == 0:
                closed.append((min(a, b), max(a, b)))
        if (u > 0) != (v > 0):
            cuts.append(Q(a*v - b*u, v-u))
    cuts.sort()
    require(len(cuts) % 2 == 0, "odd number of crossings")
    return merged(closed + list(zip(cuts[::2], cuts[1::2])))


def intersect(f, g, faces, planes, points, edges):
    n, d = planes[f]
    m, e = planes[g]
    direction = cross(n, m)
    shared = set(faces[f]) & set(faces[g])
    if direction == ZERO:
        require(any(d*m[i] != e*n[i] for i in range(3)), f"{f}, {g}: coincident planes")
        require(not shared, f"{f}, {g}: distinct parallel planes with shared vertices")
        return []
    axis = next(i for i, value in enumerate(direction) if value)
    a = section(faces[f], points, planes[g], axis)
    b = section(faces[g], points, planes[f], axis)
    actual = merged((max(x, z), min(y, w)) for x, y in a for z, w in b
                    if max(x, z) <= min(y, w))
    isolated = sorted(shared - {v for edge in edges for v in edge})
    expected = [tuple(sorted((points[u][axis], points[v][axis]))) for u, v in edges]
    expected.extend((points[v][axis], points[v][axis]) for v in isolated)
    require(actual == merged(expected), f"{f}, {g}: intersection differs from shared edges and vertices")
    return isolated


def double_cycles(graph):
    """Report cycles only when every nonisolated node has degree two."""
    if any(len(row) != 2 for row in graph.values()):
        return None
    remaining = set(graph)
    result = []
    while remaining:
        start = min(remaining)
        cycle = [start]
        remaining.remove(start)
        nxt = min(graph[start])
        while nxt != start:
            remaining.remove(nxt)
            cycle.append(nxt)
            nxt, = graph[nxt] - {cycle[-2]}
        result.append(cycle)
    return result


def contacts(faces, planes, points, by_pair, mode):
    result = []
    double = defaultdict(set)
    for f, g in combinations(faces, 2):
        edges = sorted(by_pair.get(frozenset((f, g)), []))
        isolated = intersect(f, g, faces, planes, points, edges)
        if mode != "surface":
            require(edges, f"{f}, {g}: no shared edge")
        if mode == "strict":
            require(len(edges) == 1 and not isolated, f"{f}, {g}: expected a single edge only")
        if len(edges) == 2:
            double[f].add(g)
            double[g].add(f)
        result.append(dict(faces=[f, g], edges=[list(edge) for edge in edges], vertices=isolated))
    return result, double_cycles(double)


def opening(u, v):
    # sign(cos)*cos² is rational and strictly decreasing on [0, pi].
    product = dot(u, v)
    return Q(product*abs(product), dot(u, u)*dot(v, v))


def radians(score):
    return math.atan2(math.sqrt(1-abs(score)), math.copysign(math.sqrt(abs(score)), score))


def angles(faces, points, planes, edges, incidence):
    parts = defaultdict(list)
    notches = []
    for f, cycle in faces.items():
        normal, _ = planes[f]
        for i, (v, w) in enumerate(pairs(cycle)):
            u = sub(points[cycle[i-1]], points[v])
            t = sub(points[w], points[v])
            score = opening(u, t)
            angle = radians(score)
            if det(u, t, normal) > 0:
                notches.append((score, f, v))
                angle = math.tau - angle
            parts[v].append(angle)
    defects = {v: math.tau - math.fsum(parts[v]) for v in points}
    # A nonflat trivalent star with three short arcs has positive defect.
    # A reflex face corner makes the angle sum exceed 2*pi.
    trivalent = all(len(row) == 3 for row in incidence.values())
    if trivalent:
        saddles = sorted({v for _, _, v in notches})
    else:
        saddles = sorted(v for v, k in defects.items() if k < -1e-10)
    folds = []
    for sides in edges.values():
        (f, u, v), (g, _, _) = sides
        n, m = planes[f][0], planes[g][0]
        if det(sub(points[v], points[u]), n, m) < 0:
            folds.append(dict(faces=[f, g], edge=[u, v],
                              degrees=180 + math.degrees(radians(opening(n, m)))))
    folds.sort(key=lambda item: (item["faces"], item["edge"]))
    notches.sort(key=lambda t: (-t[0], t[1], t[2]))
    cuts = [dict(face=f, vertex=v, degrees=math.degrees(radians(score)))
            for score, f, v in notches]
    return dict(cuts=cuts, minOpening=cuts[0]["degrees"] if cuts else None,
                folds=folds, defects=defects, saddles=saddles, saddleSignsExact=trivalent)


def verify(model, mode="broad", *, validation_only=False):
    """Check every face pair. In validation-only mode return genus and incidence."""
    require(mode in ("strict", "broad", "surface"), "unknown adjacency mode")
    points, scale = coordinates(model)
    raw = model["faces"]
    planes = {f: face_plane(f, cycle, points) for f, cycle in raw.items()}
    edges, by_pair, incidence, signs = topology(raw, points)
    pairs_data, cycles = contacts(raw, planes, points, by_pair, mode)
    chi = len(points) - len(edges) + len(raw)
    require(chi <= 2 and chi % 2 == 0, "invalid Euler characteristic")
    volume6 = sum(signs[f] * det(points[cycle[0]], points[u], points[v])
                  for f, cycle in raw.items() for u, v in pairs(cycle))
    require(volume6, "zero signed volume")
    if volume6 < 0:
        signs = {f: -sign for f, sign in signs.items()}
    faces = {f: (c[:] if signs[f] > 0 else [c[0], *c[:0:-1]]) for f, c in raw.items()}
    planes = {f: (tuple(signs[f]*t for t in n), signs[f]*d) for f, (n, d) in planes.items()}
    equations = {}
    for f, (n, d) in planes.items():
        common = math.gcd(scale, d)
        equations[f] = [*(t*scale//common for t in n), d//common]
    # If redundantly declared in the input, the canonical certificate must match.
    certificate = dict(planes=equations, contacts=pairs_data, incidence=incidence)
    for field in certificate:
        if field in model:
            require(model[field] == certificate[field], f"inconsistent {field} certificate")

    # All geometry, topology, volume and certificate checks run in both modes.
    # The search queue needs no angles, curvature or expanded report.
    if validation_only:
        return dict(genus=1-chi//2, incidence=incidence)

    oriented_edges = {e: [(f, u, v) if signs[f] > 0 else (f, v, u)
                          for f, u, v in sides] for e, sides in edges.items()}
    measures = angles(faces, points, planes, oriented_edges, incidence)
    counts = Counter(len(row["edges"]) for row in pairs_data)
    return dict(name=model.get("name", ""), source=model.get("source", ""),
                vertices={v: [str(Q(x, scale)) for x in p] for v, p in points.items()},
                V=len(points), E=len(edges), F=len(faces),
                chi=chi, genus=1-chi//2, volume=str(Q(abs(volume6), 6*scale**3)),
                valence={v: len(row) for v, row in incidence.items()},
                arity={f: len(c) for f, c in faces.items()}, faces=faces,
                pairCounts={str(k): n for k, n in sorted(counts.items())},
                doubleCycles=cycles, strict=all(len(p["edges"]) == 1 and not p["vertices"]
                                               for p in pairs_data),
                broad=all(p["edges"] for p in pairs_data), **certificate, **measures)


def certificates():
    """Compact deterministic JSON of redundant, checkable reference data."""
    lines = ["{"]
    for name in EXAMPLES:
        report = verify(load(MODELS / f"{name}.json"))
        lines.append(f'  "{name}": {{')
        for field in ("planes", "incidence"):
            lines.append(f'    "{field}": {{')
            rows = report[field].items()
            lines.append(",\n".join(f'      "{k}": {json.dumps(value)}' for k, value in rows))
            lines.append("    },")
        lines.append('    "contacts": [')
        lines.append(",\n".join("      " + json.dumps(row) for row in report["contacts"]))
        lines.append("    ]")
        lines.append("  }" + ("," if name != EXAMPLES[-1] else ""))
    return "\n".join(lines + ["}"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("models", nargs="*", type=Path)
    parser.add_argument("--mode", choices=("strict", "broad", "surface"), default="broad")
    parser.add_argument("--json", action="store_true", help="print full certificates")
    parser.add_argument("--certificates", action="store_true", help="print reference tables")
    args = parser.parse_args()
    if args.certificates:
        if args.models or args.json or args.mode != "broad":
            parser.error("--certificates takes no other arguments")
        print(certificates())
        return
    paths = args.models or [MODELS / f"{name}.json" for name in EXAMPLES]
    results = []
    for path in paths:
        try:
            result = verify(load(path), args.mode)
        except (ValueError, OSError) as exc:
            parser.error(f"{path}: {exc}")
        results.append(result)
        if not args.json:
            opening_deg = result["minOpening"]
            minimum = "-" if opening_deg is None else f"{opening_deg:.6f}"
            cycles = result["doubleCycles"]
            shapes = sorted(map(len, cycles)) if cycles is not None else "not cycles"
            print(f"{path.stem}: V/E/F={result['V']}/{result['E']}/{result['F']}"
                  f" g={result['genus']} pairs={result['pairCounts']} double={shapes}"
                  f" cuts={len(result['cuts'])} folds={len(result['folds'])}"
                  f" saddles={len(result['saddles'])} min_deg={minimum}")
    if args.json:
        print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
