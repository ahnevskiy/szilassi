"""Certified open boxes in the plane search. All arithmetic is exact.

Use a separate positive max-norm normalization on each plane equation.
Bit i on an edge means retaining (0) or complementing (1) transverse marks.
For a nonvertex triple, changing the sign of a designated normal determinant
toggles this bit on every incident edge, provided the relevant four-row
determinants keep their signs. A proof needs signs only on the four-row
determinants of its implications. Their preservation is certified below.
"""
from fractions import Fraction
from itertools import product

from experiments.strict15 import chart


def minor3(m, i, j):
    a, b, c = [[v for t, v in enumerate(r) if t != j]
               for k, r in enumerate(m) if k != i]
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def distance(m):
    """Distance from row-normalized m to singular matrices in the max-entry norm."""
    cof = [[(-1)**(i+j)*minor3(m, i, j) for j in range(4)] for i in range(4)]
    det = sum(a*b for a, b in zip(cof[0], m[0]))
    if det == 0:
        return Fraction(0)
    # A = diag(1/scale) m. Enumerate 8 of 16 corners up to a global minus sign.
    scale = [max(map(abs, row)) for row in m]
    adj = [[c*scale[k] for k, c in enumerate(r)] for r in zip(*cof)]
    norm = 0
    for b, c, d in product((-1, 1), repeat=3):
        norm = max(norm, sum(abs(x+b*y+c*z+d*w) for x, y, z, w in adj))
    return Fraction(abs(det), norm)


def support(ends, a, b):
    triple = set(a[:2]) | set(b[:2])
    for edge in (a[:2], b[:2]):
        k, = triple.difference(edge)
        for t in ends[tuple(edge)]:
            yield tuple(sorted((*t, k)))


def bound(record):
    g, crossings = chart.implications(record)
    ends, _ = chart.edge_ends(record)
    p = record["planes"]
    margins = {}
    weights = {}
    for a, nexts in g.items():
        for b in nexts:
            quads = list(support(ends, a, b))
            for q in quads:
                if q not in margins:
                    margins[q] = distance([p[k] for k in q])
            weights[a, b] = min(margins[q] for q in quads)

    def test(t):
        lean = {a: [b for b in nxt if weights[a, b] >= t] for a, nxt in g.items()}
        return chart.contradiction(lean) or chart.odd_face(lean, len(p))

    # The existence of either certificate is monotone as edges are added.
    # An inconsistent graph already gives a two-path obstruction.
    thresholds = sorted(set(weights.values()))
    lo, hi = 0, len(thresholds)
    result = None
    while lo < hi:
        mid = (lo + hi)//2
        proof = test(thresholds[mid])
        if proof:
            result = proof
            lo = mid + 1
        else:
            hi = mid
    if not result:
        return None
    chains = result["chains"] if isinstance(result, dict) else result
    used = sorted({q for path in chains for a, b in zip(path, path[1:])
                   for q in support(ends, a, b)})
    radius = min(margins[q] for q in used)
    return dict(scheme=record["scheme"], planes=p, crossings=crossings,
                proof=result, radius=str(radius), support=[list(q) for q in used])
