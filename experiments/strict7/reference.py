"""Exact reference for stretching. Coefficients from the a=2, b=-1, c=-3 family."""

from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json

if __package__:
    from .audit import audit, check
else:
    from audit import audit, check


# nx*x + ny*y + nz*z + c = 0
PLANES = dict(zip("0123456", [
    (0, 0, 1, 0), (6, 0, 2, -6), (0, 2, -1, -6), (-2, 2, -3, -6),
    (-6, 0, 2, -6), (0, -2, -1, -6), (2, -2, -3, -6),
]))


def det(rows):
    if not rows:
        return 1
    return sum((-1)**i * row[0] * det([r[1:] for r in rows[:i]+rows[i+1:]])
               for i, row in enumerate(rows))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def solve(cols, rhs):
    d = det(cols)
    check(d != 0, "singular system")
    return tuple(Q(det(cols[:i]+[rhs]+cols[i+1:]), d) for i in range(len(cols)))


def point(label):
    rows = [PLANES[k] for k in label]
    return solve(list(zip(*[r[:3] for r in rows])), tuple(-r[3] for r in rows))


def height(plane, p):
    a, b, c, d = PLANES[plane]
    return p[0]*a + p[1]*b + p[2]*c + d


def turn(a, b, c):
    return det([sub(b, a), sub(c, a)])


def contains(poly, p):
    """Closed polygon, by parity of rightward crossings of a horizontal ray."""
    inside = False
    x, y = p
    for a, b in zip(poly, poly[1:] + poly[:1]):
        if not turn(a, b, p) and all(min(i, j) <= k <= max(i, j)
                                     for i, j, k in zip(a, b, p)):
            return True
        if (a[1] > y) != (b[1] > y):
            if a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1]) > x:
                inside = not inside
    return inside


def projection(f, p):
    skip = next(i for i, c in enumerate(PLANES[f][:3]) if c)
    return p[:skip] + p[skip+1:]


def simple(poly):
    edges = list(zip(poly, poly[1:]+poly[:1]))
    area2 = sum(det([a, b]) for a, b in edges)
    check(area2, "zero area")
    for (a, b), (c, d) in combinations(edges, 2):
        if {a, b}.isdisjoint({c, d}):
            check(turn(a, b, c)*turn(a, b, d) > 0 or
                  turn(c, d, a)*turn(c, d, b) > 0, "intersecting edges")
    return area2


def check_pair(f, g, points, loops, poly):
    """Split the common line at every boundary point of either slice."""
    a, b = [p for v, p in points.items() if f in v and g in v]
    direction = sub(b, a)
    i = next(i for i, d in enumerate(direction) if d)
    cuts = {Q(0), Q(1)}
    for face, plane in ((f, g), (g, f)):
        cycle = loops[face]
        for u, v in zip(cycle, cycle[1:] + cycle[:1]):
            p, q = points[u], points[v]
            hp, hq = height(plane, p), height(plane, q)
            if hp == 0:
                cuts.add((p[i]-a[i])/direction[i])
            if hp*hq < 0:
                x = p[i] + hp/(hp-hq)*(q[i]-p[i])
                cuts.add((x-a[i])/direction[i])
    ordered = sorted(cuts)
    samples = cuts | {(x+y)/2 for x, y in zip(ordered, ordered[1:])}
    for t in samples:
        p = tuple(x + t*d for x, d in zip(a, direction))
        both = all(contains(poly[h], projection(h, p)) for h in (f, g))
        check(both == (0 <= t <= 1), ("extra contact", f, g, t))


def normalized(data):
    """Normalize actual minors by the documented gauge and compare to the search."""
    rows = PLANES.copy()
    for f in "01234":
        other = [PLANES[i] for i in "01234" if i != f]
        if det(other) < 0:
            rows[f] = tuple(-x for x in rows[f])
    if det([rows[k] for k in "0123"]) < 0:
        rows = {k: (-r[0], *r[1:]) for k, r in rows.items()}
    for f in "56":
        if det([rows[k] for k in "012"+f]) < 0:
            rows[f] = tuple(-x for x in rows[f])

    def signs(keys):
        values = [det([rows[k][:len(key)] for k in key]) for key in keys]
        check(all(values), "nongeneric reference")
        return "".join("+" if x > 0 else "-" for x in values)

    B = signs(data["bracket_order"])
    D = signs(data["normal_order"])
    if D[0] == "-":
        D = D.translate(str.maketrans("+-", "-+"))
    match, = [c for c in data["cases"] if c["brackets"] == B and c["normals"] == D]
    return match


def reference(data):
    audit(data)
    matched = normalized(data)
    loops = data["face_cycles"]
    points = {v: point(v) for v in data["normal_order"]}
    check(len(set(points.values())) == 14, "coincident vertices")
    for v, p in points.items():
        check(all((height(f, p) == 0) == (f in v) for f in PLANES), "incidence")

    polygons = {f: [projection(f, points[v]) for v in loop] for f, loop in loops.items()}
    for f, poly in polygons.items():
        area = simple(poly)
        for i, v in enumerate(loops[f]):
            value = area*turn(poly[i-1], poly[i], poly[(i+1) % 6])
            check(value and (value < 0) == (v in matched["reflex_by_face"][f]),
                  ("turn mismatch", f, v))
    for f, g in combinations(PLANES, 2):
        check_pair(f, g, points, loops, polygons)

    hull = matched["extreme_candidates"]
    check(hull == ["124", "145", "235", "256"], "reference hull")
    columns = [(*points[v], 1) for v in hull]
    for v, p in points.items():
        weights = solve(columns, (*p, 1))
        check(min(weights) >= 0 and sum(weights) == 1, ("barycentric", v))
    for witness in matched["nonextreme"]:
        v, w = witness["v"], witness["w"]
        coeffs = solve([sub(points[u], points[v]) for u in witness["neighbors"]],
                       sub(points[w], points[v]))
        signs = [(x > 0) - (x < 0) for x in coeffs]
        check(signs == witness["coefficient_signs"], "coefficient check")

    heights = {v: p[0]+p[1] for v, p in points.items()}
    limits = {}
    for v in matched["positive"]:
        delta = [heights[u]-heights[v] for u in points if len(set(u) & set(v)) == 2]
        check(len(delta) == 3 and all(delta), "zero axial component")
        # Angles between rays of equal limiting sign tend to 0, others to pi.
        limits[v] = 2 - sum(x*y < 0 for x, y in combinations(delta, 2))
    check(limits == {"012": 0, "045": 0, **dict.fromkeys(hull, 2)}, "limit")
    return limits


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("certificates.json").read_text(encoding="utf-8"))
    print("Limits in units of pi:", reference(data))
