"""Interval Newton proof of a strict local maximum on the reduced 3D boundary.
Run python -B -m experiments.evolution.local_peak. See docs/17-curvature-peak.md.
"""

from decimal import localcontext
from itertools import combinations

from experiments.surfaces.verify import MODELS, cross, det, dot, load, pairs, sub

from .peak_intervals import PI, PRECISION, D, I, Jet, const, solve, variables


def reduced(v):
    x, z, k = v
    eps = I(1) / 50
    c = (1 - x * x / 4).sqrt()
    d = (I(1) / 2 - x * x / 4) / c
    h = (c * c - d * d).sqrt()
    j = I(1) / 24
    i = 8 * x * (3 - x * x).sqrt() - 1
    f = 1 / z - 1
    a = (49 * k - f) / 1175
    b = 1176 * a
    g = f - a
    p = 1 - g * (z - eps) / (1 - z + eps)
    n = 49 * a

    def bc(B, C):
        return B / (1 + B + C), C / (1 + B + C)

    def sq(U, V):
        B, C = U[0] - V[0], U[1] - V[1]
        return x * x * B * (B + C) + C * C

    R = (I(0), z - eps)
    r = (b / (49 * k) - p) / (n - b / 49)
    U = bc(r, (1 + k * r) / (49 * k))
    r = (f * i - 1) / (k - f * j)
    T = bc(r, i + j * r)
    r = (a * i - p) / (n - a * j)
    M = bc(r, i + j * r)
    F1 = sq(R, U) - eps * eps
    F2 = sq(T, M) - eps * eps
    r, s = 1 / (1 + i), 1 / (1 + j)
    assert all(v.sign() > 0 for v in (x, z - eps, k - 1, g, a, b, p, 1 - p, i, j, 1 - r, 1 - s))
    theta = (2 * c / x).atan()
    ka = 2 * PI - 2 * theta
    kc = PI / 3 + 2 * theta
    dx = 1 - (r + s) / 2 + r * s * (1 - x * x / 2)
    assert dx.sign() > 0
    phi = (((1 - r + r * r) * (1 - s + s * s) - dx * dx).sqrt() / dx).atan()
    kd = 2 * PI - (I(3).sqrt() * r / (2 - r)).atan() - (I(3).sqrt() * s / (2 - s)).atan() - phi
    kp = 2 * (x * c / ((k - 1) * z + x * x / 2)).atan()
    H = 2 * ka + kc + kd
    score = H / (H + kp)
    chart = [k, g, a, b, p, I(0), i, j, x, x / 2, c, x / 2, d, h, I(0)]
    return F1, F2, score, chart


def equations(box):
    f, g, obj, _ = reduced(variables(variables(box)))
    extremum = det(obj.d, f.d, g.d)
    return [f.v, g.v, extremum]


def root():
    center = list(
        map(
            I,
            (
                ".18788772513401068920312781116244331",
                ".04009357041716024239730744930036508",
                "305.88210028841626354961593056329258",
            ),
        )
    )
    box = [c + I(-D(h), D(h)) for c, h in zip(center, ["1e-27", "1e-27", "1e-23"])]
    J = [r.d for r in equations(box)]
    residual = [r.v for r in equations(center)]
    offset = solve(J, residual)
    N = [c - v for c, v in zip(center, offset)]
    print("Interval Newton correction", offset)
    assert all(B.lo < x.lo < x.hi < B.hi for B, x in zip(box, N))
    tangent = cross(J[0], J[1])
    second = dot(J[2], tangent) / (tangent[0] * tangent[0])
    assert second.hi < 0
    print("Second derivative on active curve", second)
    _, _, score, chart = reduced(N)
    print("Enclosed C in boundary chart", score.lo, score.hi)
    assert D(".99795416695418331804972925") < score.lo
    assert score.hi < D(".99795416695418331804972926")
    return N, chart


BASE = load(MODELS / "szilassi.json")
HULL = ["124", "145", "235", "256"]
SHORT = [
    ("012", "023"),
    ("023", "034"),
    ("045", "056"),
    ("045", "145"),
    ("016", "136"),
    ("135", "235"),
]
DIAM = list(combinations(HULL, 2))[1:]
NAMES = ["D" + a + b for a, b in DIAM] + ["L" + a + b for a, b in SHORT] + ["volume", "eta", "t"]
COLLINEAR = {
    "124": {"012", "246"},
    "145": {"045", "135"},
    "012": {"124", "023"},
    "045": {"145", "056"},
}


def geom(q):
    k, g, a, b, p, e, i, j, x, y, z, u, v, w, t = q
    n = b * j * (1 + e)
    O = const(0, x)
    A = (O, O, O)
    B = (x, O, O)
    C = (y, z, O)
    P = (u, v, w)

    def pt(R, S, U, W):
        return tuple(
            (R * a0 + S * b0 + U * c0 + t * W * d0) / (R + S + U + t * W)
            for a0, b0, c0, d0 in zip(A, B, C, P)
        )

    f = g + a
    h = g + b
    vtx = dict(zip(HULL, [A, B, C, P]))
    vtx["012"] = pt(f, 0, 1, a)
    vtx["023"] = pt(1, 0, (1 - p) / g, p)
    r = (b / h - p) / (n - b * k / h)
    vtx["034"] = pt(1, r, (1 + k * r) / h, b * (1 + k * r) / h)
    vtx["045"] = pt(0, h, k, b * k)
    vtx["056"] = pt(0, 1, j, k - g * j)
    r = (i * f - 1) / (k - j * f)
    vtx["016"] = pt(1, r, i + j * r, a * (i + j * r))
    vtx["135"] = pt(0, a, n, a * n)
    r = (a * i - p) / (n - a * j)
    vtx["136"] = pt(1, r, i + j * r, a * (i + j * r))
    vtx["246"] = pt(1, 0, i, b * i)
    r = (n - b * j) / (b * i - p)
    vtx["346"] = pt(r, 1, i * r + j, b * (i * r + j))
    return vtx


def norm(v):
    return dot(v, v).sqrt()


def angle0(u, v, collinear):
    x = dot(u, v)
    y = cross(u, v)
    sgn = x.sign()
    assert sgn != 0
    if collinear:
        # Projective incidence forces this cross product to vanish at t=0
        # throughout the chart. The right derivative of its norm is ||y_t||.
        assert all(w.v.lo <= 0 <= w.v.hi for w in y)
        speed = norm([w.d[-1] for w in y])
        assert speed.lo > 0
        return Jet(I(0) if sgn > 0 else PI, [I(0)] * 14 + [speed / x.v])
    theta = (norm(y) / x).atan()
    return theta if sgn > 0 else theta + PI


def full(q):
    pts = geom(q)

    def dist(a, b):
        return norm(sub(pts[a], pts[b]))

    faces = BASE["faces"]
    oriented = {(a, b) for f in faces.values() for a, b in pairs(f)}
    assert len(oriented) == 42 and all((b, a) in oriented for a, b in oriented)
    vol = sum(det(pts[f[0]], pts[u], pts[v]) for f in faces.values() for u, v in pairs(f)) / 6
    vol = vol * vol.sign()
    assert vol.sign() > 0
    values = []
    for i in HULL + ["012", "045"]:
        ids = [j for j in pts if len(set(j) & set(i)) == 2]
        assert len(ids) == 3
        angles = []
        for j, k in combinations(ids, 2):
            u, v = sub(pts[j], pts[i]), sub(pts[k], pts[i])
            angles.append(angle0(u, v, COLLINEAR.get(i) == {j, k}))
        values.append(2 * PI - sum(angles))
    score = sum(values[:4]) / sum(values)
    for i, j in oriented:
        if (i, j) not in SHORT and (j, i) not in SHORT:
            assert dist(i, j).v.lo > D(".02")
    for f in faces.values():
        twice = [sum(cross(pts[a], pts[b])[j] for a, b in pairs(f)) for j in range(3)]
        assert norm(twice).v.lo > D(".02")
    assert dist("124", "145").v.hi < 1
    cons = (
        [1 - dist(a, b) for a, b in DIAM]
        + [dist(a, b) - I(1) / 50 for a, b in SHORT]
        + [vol - I(1) / 100, q[5], q[-1]]
    )
    assert all(c.v.lo <= 0 <= c.v.hi for c in cons)
    return score, cons


def kkt(chart):
    obj, g = full(variables(chart))
    print("Independent angle formula", obj.v.lo, obj.v.hi)
    assert D(".99795416695418331804972925") < obj.v.lo
    assert obj.v.hi < D(".99795416695418331804972926")
    # Omit coordinate x. The missing equation follows from stationarity on the curve.
    idx = [i for i in range(15) if i != 8]
    mat = [[a.d[i] for a in g] for i in idx]
    rhs = [-obj.d[i] for i in idx]
    lam = solve(mat, rhs)
    miss = obj.d[8] + dot(lam, [a.d[8] for a in g])
    assert miss.lo <= 0 <= miss.hi
    print("Omitted residual", miss)
    for name, value in zip(NAMES, lam):
        print(name, value)
        assert value.lo > 0
    return lam


def chamber(q):
    """Certify one connected region of strict realizations adjacent to the peak."""
    from . import projective as seed

    seed.family()

    def exact(x):
        return I(x.numerator) / x.denominator

    seed_values = [
        seed.K,
        seed.G,
        seed.ALPHA,
        seed.BETA,
        seed.P,
        seed.N / (seed.BETA * seed.J) - 1,
        seed.I,
        seed.J,
    ]
    region = [r + I("-1e-7", "1e-7") for r in q[:8]]
    region[5] = I(0, "1e-7")
    for test, box in zip(seed_values, region):
        assert box.lo < exact(test).lo < exact(test).hi < box.hi
    k, g, a, b, p, e, i, j = region
    n = b * j * (1 + e)
    rows = [
        list(map(I, row))
        for row in [
            (1, k, -g, -1),
            (0, 0, -a, 1),
            (0, 1, 0, 0),
            (-p, -n, 0, 1),
            (0, 0, -b, 1),
            (1, 0, 0, 0),
            (-i, -j, 1, 0),
        ]
    ]

    def det4(ids):
        mat = [rows[j] for j in ids]
        return sum(
            (-1) ** (3 - r) * row[3] * det(*(s[:3] for h, s in enumerate(mat) if h != r))
            for r, row in enumerate(mat)
        )

    for ids in combinations(range(7), 4):
        if ids == (3, 4, 5, 6):
            # In row order 3456 the exact determinant is n-b*j = b*j*e.
            assert b.lo > 0 and j.lo > 0
        else:
            assert det4(ids).sign() != 0
    for label in BASE["vertices"]:
        tri = [rows[int(f)] for f in label]
        h = [(-1) ** k * det(*(r[:k] + r[k + 1 :] for r in tri)) for k in range(4)]
        total = sum(h)
        assert total.sign() != 0
        for num, v in enumerate(h):
            if label == "346" and num == 0:
                # The ratio a/b = beta*j*eta/(beta*i-p) is strictly positive.
                assert (b * i - p).lo > 0 and (h[1] / total).lo > 0
            else:
                assert (v / total).lo >= 0, (label, num, v / total)
    print("Chamber checked, including the exact strict reference realization.")


def recovery_checks(q):
    """Denominators and strict inequalities in the inverse chart, section 7."""
    k, g, a, b, p, _e, i, j, x, y, z, _u, _v, w, _t = q
    pts = geom(q)
    abc = {}
    assert x.lo > 0 and z.lo > 0 and w.lo > 0
    for label, (X, Y, Z) in pts.items():
        if label == "256":
            continue
        assert Z.lo <= 0 <= Z.hi
        C = Y / z
        B = (X - C * y) / x
        A = 1 - B - C
        abc[label] = (A, B, C)
        if label not in HULL:
            assert max(A.hi, B.hi, C.hi) < D(".9999999")
    for s, r in [
        ("012", 2),
        ("016", 1),
        ("045", 2),
        ("023", 0),
        ("135", 1),
        ("246", 0),
        ("056", 1),
        ("136", 0),
        ("346", 1),
        ("346", 2),
    ]:
        assert abc[s][r].lo > 0
    assert a.lo > 0 and (b - a).lo > 0 and (b * i - p).lo > 0
    assert (b * j - k + g * j).lo > 0 and (k - g * j).lo > 0
    assert (abc["012"][2] - abc["023"][2]).lo > 0
    assert (abc["056"][2] - abc["045"][2]).lo > 0
    print("Inverse chart denominators and extremal vertices checked.")


def certify():
    """Verify the interval Newton root, signs, all constraints and inverse chart."""
    with localcontext() as ctx:
        ctx.prec = PRECISION
        box, q = root()
        multipliers = kkt(q)
        chamber(q)
        recovery_checks(q)
        return reduced(box)[2], multipliers


if __name__ == "__main__":
    certify()
