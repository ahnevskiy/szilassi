"""Exact threshold queries for branch 08, in SMT-LIB QF_NRA (docs/21).

Run python -B -m experiments.evolution.decision 488/489 > question.smt2
This emits a formula. It does not claim that a solver can finish the query.
"""

import argparse
from decimal import localcontext
from fractions import Fraction as Q
from itertools import combinations, pairwise

from experiments.surfaces.verify import MODELS, cross, det, dot, load, pairs, sub

from .concentration import HULL, INNER
from .peak_intervals import I

FACES = load(MODELS / "szilassi.json")["faces"]
EDGES = sorted({tuple(sorted(e)) for f in FACES.values() for e in pairs(f)})


class Expression(str):
    """Polynomial expressions with integer literals and real unknowns."""

    def __add__(self, other):
        return Expression(f"(+ {self} {other})")

    __radd__ = __add__

    def __sub__(self, other):
        return Expression(f"(- {self} {other})")

    def __rsub__(self, other):
        return Expression(f"(- {other} {self})")

    def __neg__(self):
        return Expression(f"(- {self})")

    def __mul__(self, other):
        return Expression(f"(* {self} {other})")

    __rmul__ = __mul__


class System:
    def __init__(self):
        self.lines = ["(set-logic QF_NRA)"]
        self.names = set()

    def real(self, name=None):
        name = name or f"r{len(self.names)}"
        if name in self.names:
            raise ValueError(f"duplicate variable {name}")
        self.names.add(name)
        self.lines.append(f"(declare-fun {name} () Real)")
        return Expression(name)

    def test(self, op, left, right=0):
        self.lines.append(f"(assert ({op} {left} {right}))")

    def one_of(self, value, choices):
        equalities = " ".join(f"(= {x} {value})" for x in choices)
        self.lines.append(f"(assert (or {equalities}))")

    def bind(self, expression):
        x = self.real()
        self.test("=", x, expression)
        return x

    def root(self, numerator, denominator=1):
        # All denominators and radicands in a strict configuration are positive.
        x = self.real()
        self.test(">", x)
        self.test("=", x * x * denominator, numerator)
        return x

    def text(self):
        return "\n".join([*self.lines, "(check-sat)", ""])


def strict_points(sys):
    """The inequalities of §15.2, with no free signs and AB = 1."""
    k, g, d, u, v, ell, m, i, j = (
        sys.real(n) for n in ("k", "gamma", "delta", "u", "v", "ell", "m", "i", "j")
    )
    for value in (k, g, d, u, v - u, 1 - v, ell, m, i, j):
        sys.test(">", value)
    fu, fv = g * (1 - u) + d * u, g * (1 - v) + d * v
    sys.test("<", u, ell * fu)
    sys.test("<", ell * fv, v)
    sys.test("<", k * (1 - v), j * fv)
    sys.test("<", j * fu, k * (1 - u))
    sys.test("<", ell * (1 - u), i * u)
    sys.test("<", j * v, m * (1 - v))
    rows = (
        (1, k, -g, -d),
        (0, 0, -u, 1 - u),
        (0, 1, 0, 0),
        (-ell, -m, 0, 1),
        (0, 0, -v, 1 - v),
        (1, 0, 0, 0),
        (-i, -j, 1, 0),
    )
    cx, cy, dx, dy, dz = (sys.real(n) for n in ("cx", "cy", "dx", "dy", "dz"))
    sys.test(">", cy)
    sys.test(">", dz)
    hull = ((0, 0, 0), (1, 0, 0), (cx, cy, 0), (dx, dy, dz))
    pts = dict(zip(HULL, hull))
    for label in sorted({v for f in FACES.values() for v in f} - set(HULL)):
        weights = [sys.real(f"b{label}_{p}") for p in range(4)]
        for w in weights:
            sys.test(">=", w)
        sys.test("=", sum(weights), 1)
        for f in label:
            sys.test("=", dot(rows[int(f)], weights))
        pts[label] = tuple(sys.bind(dot(axis, weights)) for axis in zip(*hull))
    return pts


def thresholds(sys, pts):
    def square(v):
        return dot(v, v)

    size = sys.real("diameter2")
    ds = [sys.bind(square(sub(pts[a], pts[b]))) for a, b in combinations(HULL, 2)]
    for value in ds:
        sys.test("<=", value, size)
    sys.one_of(size, ds)
    for a, b in EDGES:
        sys.test(">=", 2500 * square(sub(pts[a], pts[b])), size)
    terms = []
    for f in FACES.values():
        ps = [pts[a] for a in f]
        area = tuple(sys.bind(sum(axis)) for axis in zip(*(cross(x, y) for x, y in pairs(ps))))
        sys.test(">=", 2500 * square(area), size * size)
        terms.extend(det(ps[0], x, y) for x, y in pairwise(ps[1:]))
    six = sys.bind(sum(terms))
    sys.test(">=", 2500 * six * six, 9 * size * size * size)


def product(a, b):
    c, s = a
    x, y = b
    return c * x - s * y, c * y + s * x


def half(arithmetic, cosine):
    c = arithmetic.bind(cosine)
    return arithmetic.root(1 + c, 2), arithmetic.root(1 - c, 2)


def defect(arithmetic, pts, center):
    """Returns (cos(K/16), sin(K/16)). All three corners are convex."""
    rays = [sub(pts[a if b == center else b], pts[center]) for a, b in EDGES if center in (a, b)]
    lengths = [arithmetic.root(dot(v, v)) for v in rays]
    angle = (1, 0)
    for i, j in combinations(range(3), 2):
        scale = lengths[i] * lengths[j]
        cosine_numerator = dot(rays[i], rays[j])
        c = arithmetic.root(scale + cosine_numerator, 2 * scale)
        s = arithmetic.root(scale - cosine_numerator, 2 * scale)
        angle = product(angle, (c, s))
    # K/2 = pi - sum(theta/2), in (0,pi).
    angle = (-angle[0], angle[1])
    for _ in range(3):
        angle = half(arithmetic, angle[0])
    return angle


def contributions(arithmetic, pts):
    def total(labels):
        a = (1, 0)
        for center in labels:
            a = product(a, defect(arithmetic, pts, center))
        return tuple(arithmetic.bind(entry) for entry in a)

    return total(HULL), total(INNER)


def scaled(arithmetic, angle, factor, bits):
    """Angle times factor/2**bits. Read the integer from the low bit up."""
    if not 0 < factor < 2**bits:
        raise ValueError("invalid factor")
    value = None
    for bit in range(bits):
        if (factor >> bit) & 1:
            value = angle if value is None else product(value, angle)
        if value is not None:
            value = half(arithmetic, value[0])
    return value[0]


def comparison(arithmetic, pts, target):
    if not isinstance(target, Q) or not 0 < target < 1:
        raise ValueError("expected a rational threshold strictly between zero and one")
    h, t = contributions(arithmetic, pts)
    a, b = target.numerator, target.denominator
    bits = b.bit_length()
    return scaled(arithmetic, t, a, bits) - scaled(arithmetic, h, b - a, bits)


def query(target):
    sys = System()
    pts = strict_points(sys)
    thresholds(sys, pts)
    sys.test(">", comparison(sys, pts, target))
    return sys.text()


class Intervals:
    """Same angle program evaluated on an exact rational witness."""

    @staticmethod
    def bind(x):
        return x

    @staticmethod
    def root(numerator, denominator=1):
        return (numerator / denominator).sqrt()


def margin(pts, target, precision=200):
    with localcontext() as ctx:
        ctx.prec = precision

        def exact(x):
            q = Q(x)
            return I(q.numerator) / q.denominator

        data = {label: tuple(map(exact, p)) for label, p in pts.items()}
        return comparison(Intervals(), data, target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("threshold", type=Q)
    args = parser.parse_args()
    print(query(args.threshold), end="")


if __name__ == "__main__":
    main()
