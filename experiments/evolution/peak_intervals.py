"""Small outward-rounded decimal intervals and nested first-order jets.
For the local numerical experiment only. Python standard library.
"""

from decimal import ROUND_CEILING, ROUND_FLOOR, getcontext, localcontext
from decimal import Decimal as D
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Interval certificate requires Python assertions enabled")
PRECISION = 72


def down(x):
    assert x.is_finite()
    return x.next_minus()


def up(x):
    assert x.is_finite()
    return x.next_plus()


class I:
    __slots__ = ("hi", "lo")

    def __init__(self, x, y=None):
        if isinstance(x, I):
            assert y is None
            self.lo, self.hi = x.lo, x.hi
        else:
            assert not isinstance(x, float) and not isinstance(y, float)
            self.lo, self.hi = D(x), D(x if y is None else y)
        assert self.lo <= self.hi

    def __repr__(self):
        def disp(x, mode):
            if not x:
                return "0"
            y = x.quantize(D("1e" + str(x.adjusted() - 17)), rounding=mode)
            return f"{y:E}"

        return f"[{disp(self.lo, ROUND_FLOOR)}, {disp(self.hi, ROUND_CEILING)}]"

    def sign(self):
        if self.lo > 0:
            return 1
        if self.hi < 0:
            return -1
        if self.lo == self.hi == 0:
            return 0
        raise ArithmeticError(f"unresolved sign {self}")

    def __neg__(self):
        return I(self.hi.copy_negate(), self.lo.copy_negate())

    def __add__(self, o):
        if isinstance(o, Jet):
            return NotImplemented
        o = I(o)
        if self.lo == self.hi == 0:
            return o
        if o.lo == o.hi == 0:
            return self
        return I(down(self.lo + o.lo), up(self.hi + o.hi))

    __radd__ = __add__

    def __sub__(self, o):
        if isinstance(o, Jet):
            return NotImplemented
        return self + (-I(o))

    def __rsub__(self, o):
        return -self + o

    def __mul__(self, o):
        if isinstance(o, Jet):
            return NotImplemented
        o = I(o)
        if self.lo == self.hi == 0 or o.lo == o.hi == 0:
            return I(0)
        a, b, c, d = self.lo, self.hi, o.lo, o.hi
        v = (a * c, a * d, b * c, b * d)
        return I(down(min(v)), up(max(v)))

    __rmul__ = __mul__

    def reciprocal(self):
        if self.lo <= 0 <= self.hi:
            raise ZeroDivisionError(repr(self))
        return I(down(1 / self.hi), up(1 / self.lo))

    def __truediv__(self, o):
        if isinstance(o, Jet):
            return NotImplemented
        return self * I(o).reciprocal()

    def __rtruediv__(self, o):
        return self.reciprocal() * o

    def sqrt(self):
        if self.lo <= 0:
            raise ValueError(f"nonpositive radicand {self}")
        return I(down(self.lo.sqrt()), up(self.hi.sqrt()))

    def atan(self):
        return I(atan_scalar(self.lo).lo, atan_scalar(self.hi).hi)


def atan_scalar(x):
    # Different certificates use different Decimal precisions. A cache hit
    # must reproduce the enclosure computed in the caller's context.
    ctx = getcontext()
    return _atan_cached(x, (ctx.prec, ctx.rounding, ctx.Emin, ctx.Emax, ctx.clamp))


@lru_cache(maxsize=2048)
def _atan_cached(x, context_key):
    if x < 0:
        return -_atan_cached(x.copy_negate(), context_key)
    if not x:
        return I(0)
    y = I(x)
    m = 1
    while y.hi > D(".1"):
        y = y / (1 + (1 + y * y).sqrt())
        m *= 2
    s = y
    z = y
    for i in range(1, 38):
        z = -z * y * y
        s = s + z / (2 * i + 1)
    # First omitted term has size at most .1^77/77.
    return m * (s + I("-1e-77", "1e-77"))


def const(a, model):
    if isinstance(model, Jet):
        return Jet(const(a, model.v), tuple(const(0, d) for d in model.d))
    return I(a)


class Jet:
    __slots__ = ("d", "v")

    def __init__(self, v, d):
        self.v, self.d = v, tuple(d)

    def __repr__(self):
        return f"Jet({self.v}, {self.d})"

    def __neg__(self):
        return Jet(-self.v, (-u for u in self.d))

    def sign(self):
        return self.v.sign()

    def __add__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.v + b, self.d)
        assert len(b.d) == len(self.d)
        return Jet(self.v + b.v, (x + y for x, y in zip(self.d, b.d)))

    __radd__ = __add__

    def __sub__(self, b):
        return self + (-b)

    def __rsub__(self, b):
        return (-self) + b

    def __mul__(self, b):
        if not isinstance(b, Jet):
            return Jet(self.v * b, (x * b for x in self.d))
        assert len(b.d) == len(self.d)
        return Jet(self.v * b.v, (x * b.v + self.v * y for x, y in zip(self.d, b.d)))

    __rmul__ = __mul__

    def reciprocal(self):
        p = self.v.reciprocal()
        return Jet(p, (-x * p * p for x in self.d))

    def __truediv__(self, b):
        if isinstance(b, Jet):
            return self * b.reciprocal()
        return self * I(b).reciprocal()

    def __rtruediv__(self, b):
        return self.reciprocal() * b

    def sqrt(self):
        r = self.v.sqrt()
        return Jet(r, (x / (2 * r) for x in self.d))

    def atan(self):
        return Jet(self.v.atan(), (x / (1 + self.v * self.v) for x in self.d))


def variables(values):
    return [
        Jet(v, (const(int(i == j), v) for j in range(len(values)))) for i, v in enumerate(values)
    ]


def solve(A, b):
    # Interval Gaussian elimination. Every pivot interval must exclude zero.
    a = [list(row) + [rhs] for row, rhs in zip(A, b)]
    n = len(a)
    for j in range(n):
        k = max(range(j, n), key=lambda i: min(abs(a[i][j].lo), abs(a[i][j].hi)))
        a[j], a[k] = a[k], a[j]
        p = a[j][j]
        assert p.sign() != 0
        for c in range(j + 1, n + 1):
            a[j][c] = a[j][c] / p
        for i in range(n):
            if i == j:
                continue
            w = a[i][j]
            for c in range(j + 1, n + 1):
                a[i][c] = a[i][c] - w * a[j][c]
    return [r[-1] for r in a]


with localcontext() as ctx:
    ctx.prec = PRECISION
    PI = 16 * (I(1) / 5).atan() - 4 * (I(1) / 239).atan()
