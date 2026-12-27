"""Exact extra contacts between compact limiting faces of the Szilassi surface.

All geometric predicates use rational arithmetic. Input labels are those of
the canonical scheme A. Limits must have nonzero edges and face vector areas.
"""

from fractions import Fraction as Q
from functools import cached_property
from itertools import combinations, pairwise

from experiments.evolution.check_angles import NAME, families, path
from experiments.evolution.check_limits import (
    cross,
    dot,
    faces,
    metric_check,
    pairs,
    params,
    realize,
    replace,
    sub,
)

if not __debug__:
    raise RuntimeError("Run without -O.")

ZERO, ONE = Q(0), Q(1)


def det2(x, y):
    return x[0] * y[1] - x[1] * y[0]


def at(a, b, t):
    return tuple(x + t * (y - x) for x, y in zip(a, b))


def on_segment(p, a, b):
    return det2(sub(p, a), sub(p, b)) == 0 and dot(sub(p, a), sub(p, b)) <= 0


def inside(p, polygon):
    """Include the entire contour and test the parity of ray intersections."""
    odd = False
    for a, b in pairs(polygon):
        if on_segment(p, a, b):
            return True
        if (a[1] > p[1]) != (b[1] > p[1]):
            side = det2(sub(b, a), sub(p, a))
            odd ^= (side > 0) == (b[1] > a[1])
    return odd


def hits(a, b, c, d, segment=False):
    """Parameters where line AB meets segment CD. Return ends of an overlap."""
    u, v, w = sub(b, a), sub(d, c), sub(c, a)
    den = det2(u, v)
    if den:
        t, s = det2(w, v) / den, det2(w, u) / den
        if 0 <= s <= 1 and (not segment or 0 <= t <= 1):
            return (t,)
    elif not det2(w, u):
        k = 0 if u[0] else 1
        lo, hi = sorted(((c[k] - a[k]) / u[k], (d[k] - a[k]) / u[k]))
        if segment:
            lo, hi = max(ZERO, lo), min(ONE, hi)
        if lo < hi:
            return lo, hi
        if lo == hi:
            return (lo,)
    return ()


class Face:
    def __init__(self, cycle):
        self.xyz = cycle
        self.n = tuple(map(sum, zip(*(cross(a, b) for a, b in pairs(cycle)))))
        assert any(self.n)
        self.d = dot(self.n, cycle[0])
        assert all(dot(p, self.n) == self.d for p in cycle)
        self.k = next(i for i, x in enumerate(self.n) if x)
        self.xy = tuple(self.project(p) for p in cycle)

    def project(self, p):
        return p[: self.k] + p[self.k + 1 :]

    def lift(self, v):
        n = self.project(self.n)
        return v[: self.k] + ((self.d - dot(n, v)) / self.n[self.k],) + v[self.k :]

    def line(self, a, b):
        return {t for c, d in pairs(self.xy) for t in hits(self.project(a), self.project(b), c, d)}

    def contains(self, point):
        return inside(self.project(point), self.xy)


def line_cells(start, end, cuts, allowed):
    """Each positive-dimensional cell denotes its relative interior."""
    seq = sorted(set(cuts))
    for lo, hi in pairwise(seq):
        if allowed(at(start, end, (lo + hi) / 2)):
            yield 1, (at(start, end, lo), at(start, end, hi))
    for x in seq:
        v = at(start, end, x)
        if allowed(v):
            yield 0, (v,)


def off_edge(p, a, b):
    # This predicate also works in 3D.
    u, v = sub(p, a), sub(p, b)
    return any(cross(u, v)) or dot(u, v) > 0


def coplanar_cells(f, g, start, end):
    """Sweep both polygons. Emit open strips and all cut lines/vertices."""
    assert f.k == g.k
    a, b = f.project(start), f.project(end)
    polygons = f.xy, g.xy
    edges = [edge for polygon in polygons for edge in pairs(polygon)]
    xs = {p[0] for polygon in polygons for p in polygon}
    for (p, q), (r, s) in combinations(edges, 2):
        for t in hits(p, q, r, s, True):
            xs.add(at(p, q, t)[0])
    xs = sorted(xs)

    def allowed(p):
        return not on_segment(p, a, b) and inside(p, f.xy) and inside(p, g.xy)

    def ordinate(edge, x):
        p, q = edge
        return p[1] + (q[1] - p[1]) * (x - p[0]) / (q[0] - p[0])

    for left, right in pairwise(xs):
        mid = (left + right) / 2
        lines = {
            ordinate(e, mid): e
            for e in edges
            if min(e[0][0], e[1][0]) < mid < max(e[0][0], e[1][0])
        }
        ys = sorted(lines)
        for low, high in pairwise(ys):
            if allowed((mid, (low + high) / 2)):
                yield (
                    2,
                    tuple(
                        f.lift((x, ordinate(lines[y], x)))
                        for x, y in ((left, low), (right, low), (right, high), (left, high))
                    ),
                )
        for y in ys:
            if allowed((mid, y)):
                yield 1, tuple(f.lift((x, ordinate(lines[y], x))) for x in (left, right))

    for x in xs:
        ys = set()
        for p, q in edges:
            if p[0] == q[0] == x:
                ys.update((p[1], q[1]))
            elif p[0] != q[0] and min(p[0], q[0]) <= x <= max(p[0], q[0]):
                ys.add(ordinate((p, q), x))
        for dim, cell in line_cells((x, ZERO), (x, ONE), ys, allowed):
            yield dim, tuple(map(f.lift, cell))


class Limit:
    def __init__(self, points):
        assert set(points) == set(NAME)
        assert all(isinstance(x, (int, Q)) for v in points.values() for x in v)
        self.points = {k: tuple(map(Q, v)) for k, v in points.items()}
        self.faces = {k: Face(tuple(self.points[i] for i in cycle)) for k, cycle in faces.items()}
        assert all(a != b for f in self.faces.values() for a, b in pairs(f.xyz))

    def contact_cells(self, i, j):
        f, g = self.faces[i], self.faces[j]
        p, q = sorted(set(faces[i]).intersection(faces[j]))
        a, b = self.points[p], self.points[q]
        if not any(cross(f.n, g.n)):
            yield from coplanar_cells(f, g, a, b)
        else:
            cuts = f.line(a, b) | g.line(a, b) | {ZERO, ONE}
            yield from line_cells(
                a, b, cuts, lambda x: off_edge(x, a, b) and f.contains(x) and g.contains(x)
            )

    @cached_property
    def contacts(self):
        ans = {}
        for i, j in combinations(sorted(self.faces), 2):
            dim = -1
            for value, _ in self.contact_cells(i, j):
                dim = max(dim, value)
                if dim == 2:
                    break
            if dim >= 0:
                ans[i + j] = dim
        return ans

    @cached_property
    def coincidences(self):
        return sorted(
            "".join(sorted((NAME[i], NAME[j])))
            for i, j in combinations(self.points, 2)
            if self.points[i] == self.points[j]
        )

    def self_cells(self, face):
        f = self.faces[face]
        edges = list(pairs(f.xy))
        for i, j in combinations(range(len(edges)), 2):
            a, b = edges[i]
            ts = hits(a, b, *edges[j], segment=True)
            if len(ts) == 2:
                yield i, j, 1, tuple(f.lift(at(a, b, t)) for t in ts)
            elif ts and (j - i) not in (1, len(edges) - 1):
                yield i, j, 0, (f.lift(at(a, b, ts[0])),)

    @cached_property
    def self_contacts(self):
        ans = {}
        for f in self.faces:
            for _, _, dim, _ in self.self_cells(f):
                ans[f] = max(dim, ans.get(f, -1))
        return ans


def signature(d):
    return "/".join(",".join(k for k in sorted(d) if d[k] == m) or "-" for m in (0, 1, 2))


def code(events, i, m):
    return (events.strip() or "-") + ("i" if i else "") + ("m" if m else "")


def coincident_by_flags(flags, low_i, low_m, w, split=Q(1, 2)):
    """Predicted coincidences, including the two extra equalities and mirrors."""
    alpha, beta = w[:2]
    _, _, g, _, _, L, J, I, M = params(w)
    yU = (1 - L * g(1)) / (M - L) if M != L else split * g(1)
    xU = g(1) - yU
    xT = (1 - J * g(0)) / (I - J) if I != J else split * g(0)
    yT = g(0) - xT
    if "A" in flags:
        data = {
            "PX": low_i,
            "EU": "R" in flags,
            "ER": "U" in flags,
            "QY": "U" in flags,
            "GT": yT == alpha / M,
        }
    elif "B" in flags:
        data = {
            "QY": low_m,
            "GT": "S" in flags,
            "GS": "T" in flags,
            "PX": "T" in flags,
            "EU": xU == beta / I,
        }
    elif "C" in flags:
        data = {
            "RX": low_i,
            "GY": low_m,
            "GQ": "U" in flags,
            "QY": "U" in flags,
            "UX": I * xU + J * yU == 1,
        }
    elif "D" in flags:
        data = {
            "SY": low_m,
            "EX": low_i,
            "EP": "T" in flags,
            "PX": "T" in flags,
            "TY": L * xT + M * yT == 1,
        }
    else:
        data = {"PX": "T" in flags, "QY": "U" in flags}
    return sorted(k for k, condition in data.items() if condition)


def exceptions():
    """Strictly feasible limits with extra coincident vertices."""
    for flag, extra, pair, expected in (
        ("C", {"bI": Q(8, 35)}, "UX", (Q(1, 1089), Q(7396, 6615675), Q(2401, 3484800))),
        (
            "A",
            {"p": Q(1, 12), "bI": Q(1, 45), "bM": Q(1, 3)},
            "GT",
            (Q(1, 1296), Q(2788371507, 750510342400), Q(1, 648)),
        ),
        ("D", {"bM": Q(8, 35)}, "TY", (Q(1, 1089), Q(7396, 6615675), Q(2401, 3484800))),
        (
            "B",
            {"h": Q(11, 12), "bM": Q(1, 45), "bI": Q(1, 3)},
            "EU",
            (Q(1, 1296), Q(2788371507, 750510342400), Q(1, 648)),
        ),
    ):
        base = path(flag, False, False, ZERO)
        first = Limit(realize(base))
        assert not first.coincidences
        w = replace(base, **extra)
        lim = Limit(realize(w))
        assert metric_check(lim.points) == expected
        assert lim.coincidences == [pair] == coincident_by_flags(flag, False, False, w)
        assert lim.contacts == first.contacts and lim.self_contacts == first.self_contacts
        yield flag, pair, w


def main():
    for flags, i, m in families():
        w = path(flags, i, m, ZERO)
        pts = realize(w)
        metric_check(pts)
        lim = Limit(pts)
        assert lim.coincidences == coincident_by_flags(flags, i, m, w)
        print(
            code(flags, i, m),
            signature(lim.contacts),
            signature(lim.self_contacts),
            ",".join(lim.coincidences) or "-",
        )
    for flag, pair, w in exceptions():
        print("extra", flag, pair, *w)


if __name__ == "__main__":
    main()
