"""Exhaustive reference for small arrangements of planes, independent of any gluing.

The only geometric data are the input planes. No face is distinguished. The
final exact surface checks use the general polygonal-surface verifier.
"""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations

from experiments.surfaces.verify import Invalid, verify


def _det(a, b, c):
    return (a[0]*(b[1]*c[2] - b[2]*c[1])
            - a[1]*(b[0]*c[2] - b[2]*c[0])
            + a[2]*(b[0]*c[1] - b[1]*c[0]))


def _intersections(planes):
    points = {}
    for tri in combinations(range(len(planes)), 3):
        x, y, z, d = zip(*(planes[i] for i in tri))
        w = _det(x, y, z)
        if not w:
            return None
        p = tuple(Fraction(t, w) for t in (_det(d, y, z), _det(x, d, z), _det(x, y, d)))
        for i, (a, b, c, rhs) in enumerate(planes):
            if i not in tri and a*p[0] + b*p[1] + c*p[2] == rhs:
                return None
        points[tri] = p
    return points


def _line_choices(line, known, budget):
    """Index all positive even selections by decisions on earlier lines."""
    groups = defaultdict(list)
    for count in range(2, min(len(line), 2*(budget+1)) + 1, 2):
        for ends in combinations(line, count):
            mask = sum(ends)
            # On one line the first selected point can only connect to
            # the second, and so on. Otherwise an edge contains a vertex.
            edges = tuple(zip(ends[::2], ends[1::2]))
            inside = 0
            odd = False
            for v in line:
                if v & mask:
                    odd = not odd
                elif odd:
                    inside |= v
            groups[mask & known].append((mask, edges, inside))
    return groups


def _cycle(edges):
    """Every used vertex has degree two here. Require a single component."""
    adj = defaultdict(list)
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    start = next(iter(adj))
    order = [start]
    prev, v = start, adj[start][0]
    while v != start:
        order.append(v)
        a, b = adj[v]
        prev, v = v, b if a == prev else a
    return order if len(order) == len(adj) else None


def solve(planes, genus=-1):
    """Return all embedded solutions for 4..8 exact planes ax+by+cz=d.

    The result is a set of sorted tuples of three-digit vertex names, using
    zero-based plane indices. Return None if any triple of normals is
    dependent or four planes meet. Use genus=-1 to include all genera.
    This is a small-sample oracle. Eight-plane calls can be expensive.
    """
    planes = tuple(tuple(row) for row in planes)
    n = len(planes)
    if not 4 <= n <= 8 or type(genus) is not int or genus < -1:
        raise ValueError("expected 4..8 planes and genus >= 0 or -1")
    if any(len(row) != 4 or any(not isinstance(x, (int, Fraction)) for x in row) for row in planes):
        raise ValueError("expected four exact coefficients per plane")
    points = _intersections(planes)
    if points is None:
        return None

    # General position implies trivalence. Euler gives E = 3(n-2+2g).
    # Charge one edge per pair up front, then count only additional edges.
    pairs = list(combinations(range(n), 2))
    max_edges = len(pairs) * ((n-2)//2)
    budgets = {e-len(pairs) for e in range(3*(n-2), max_edges+1, 6)
               if e >= len(pairs) and (genus == -1 or e == 3*(n-2+2*genus))}
    if not budgets:
        return set()
    limit = max(budgets)
    bits = {t: 1 << i for i, t in enumerate(points)}
    names = {v: "".join(map(str, t)) for t, v in bits.items()}
    xyz = {v: list(map(str, points[t])) for t, v in bits.items()}
    lines = []
    decided = 0
    for i, j in pairs:
        # Lexicographic order is monotone along a line: the first varying
        # coordinate orders its points exactly, with no division by a slope.
        line = [bits[t] for t in sorted(points, key=points.get) if i in t and j in t]
        known = decided & sum(line)
        lines.append((known, _line_choices(line, known, limit)))
        decided |= sum(line)

    answers = set()
    boundary = [[] for _ in range(n)]
    faces = {}

    def visit(pos, selected, interior, extra):
        if pos == len(pairs):
            if extra not in budgets:
                return
            vertices = {names[v]: xyz[v] for v in names if v & selected}
            try:
                cert = verify(dict(vertices=vertices, faces=faces), mode="broad")
            except Invalid:
                return
            if genus == -1 or cert["genus"] == genus:
                answers.add(tuple(sorted(vertices)))
            return
        i, j = pairs[pos]
        known, choices = lines[pos]
        for mask, edges, inside in choices.get(selected & known, ()):
            cost = extra + len(edges) - 1
            if cost > limit:
                break  # choices are in increasing order of edge count
            if interior & inside:
                # Two edge interiors containing the same unselected triple
                # cross in the face shared by their supporting lines.
                continue
            boundary[i].extend(edges)
            boundary[j].extend(edges)
            # With lexicographically ordered pairs, these are exactly the
            # faces whose last incident line has just been decided.
            finished = (i, j) if pos == len(pairs)-1 else (i,) if j == n-1 else ()
            for f in finished:
                cycle = _cycle(boundary[f])
                if cycle is None:
                    break
                faces[str(f)] = [names[v] for v in cycle]
            else:
                visit(pos+1, selected | mask, interior | inside, cost)
            for f in finished:
                faces.pop(str(f), None)
            del boundary[i][-len(edges):]
            del boundary[j][-len(edges):]

    visit(0, 0, 0, 0)
    return answers
