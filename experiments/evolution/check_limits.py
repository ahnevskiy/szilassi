"""Rational checks for docs/15-curvature-domain.md. Standard library only."""

import math
import random
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations

from experiments.evolution.concentration import CANDIDATE, HULL, check_size, intersect
from experiments.surfaces.verify import (
    MODELS,
    cross,
    det,
    dot,
    load,
    pairs,
    sub,
    verify,
)

if not __debug__:
    raise RuntimeError("Run this checker without -O so all certificates are evaluated.")

base = load(MODELS / "szilassi.json")
faces = verify(base, mode="strict")["faces"]
TETRA = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
REG = (Q(1, 2), Q(1, 2), Q(1, 2), Q(1, 2), Q(1, 2), Q(2), Q(2), Q(2), Q(2))
fields = ["alpha", "beta", "t", "p", "h", "lam", "mu", "bI", "bM"]


def params(w):
    alpha, beta, t, p, h, _lam, _mu, bI, bM = w
    v = (1 - beta) / (1 - alpha * beta)
    u = alpha * v
    phi = lambda z: alpha + (1 - alpha) * z
    psi = lambda z: 1 - (1 - beta) * z
    g = lambda z: (1 - t) * psi(z) + t * phi(z)
    L = phi(p) / g(p)
    J = psi(h) / g(h)
    I = L / alpha + bI
    M = J / beta + bM
    return phi, psi, g, u, v, L, J, I, M


def realize(w, hull=TETRA, split=Q(1, 2)):
    alpha, beta, _t, p, h, lam, mu, _bI, _bM = w
    phi, psi, g, u, v, L, J, I, M = params(w)
    triples = {
        "012": (g(0), 0, 0),
        "023": (g(p), 0, p),
        "045": (0, g(1), 1),
        "056": (0, g(h), h),
        "246": (beta / I, 0, 1),
        "135": (0, alpha / M, 0),
    }
    yU = (1 - L * g(1)) / (M - L) if M != L else split * g(1)
    xT = (1 - J * g(0)) / (I - J) if I != J else split * g(0)
    triples["034"] = (g(1) - yU, yU, 1)
    triples["016"] = (xT, g(0) - xT, 0)
    for label, z in (("136", 0), ("346", 1)):
        triples[label] = (
            (M * psi(z) - J * phi(z)) / (M * I - L * J),
            (I * phi(z) - L * psi(z)) / (M * I - L * J),
            z,
        )
    points = dict(zip(HULL, hull))
    for label, (x, y, z) in triples.items():
        q = u + (v - u) * z
        weight = (lam * x, mu * y, 1 - q, q)
        points[label] = tuple(
            sum(a * b for a, b in zip(weight, axis)) / sum(weight) for axis in zip(*hull)
        )
    return points


def volume(pts):
    val = sum(det(pts[f[0]], pts[u], pts[v]) for f in faces.values() for u, v in pairs(f))
    return abs(val) / 6


def recover(rows):
    pts = {k: intersect(rows, k) for k in base["vertices"]}
    hull = tuple(pts[k] for k in HULL)

    def at(f):
        return tuple(dot(rows[f][:3], point) - rows[f][3] for point in hull)

    a0, b0, c0, d0 = at(0)
    k, gamma, delta = b0 / a0, -c0 / a0, -d0 / a0
    *_, c1, d1 = at(1)
    *_, c4, d4 = at(4)
    u, v = c1 / (c1 - d1), c4 / (c4 - d4)
    a3, b3, _, d3 = at(3)
    a6, b6, c6, _ = at(6)
    l, m = -a3 / d3, -b3 / d3
    i, j = -a6 / c6, -b6 / c6
    alpha, beta = u / v, (1 - v) / (1 - u)
    lam = gamma * (1 - u) + delta * v
    t = delta * v / lam
    mu = lam / k
    L, M = l * lam / v, m * mu / v
    I, J = i * lam / (1 - u), j * mu / (1 - u)
    r = l * gamma / (1 + l * (gamma - delta))
    s = (k - j * gamma) / (k - j * (gamma - delta))
    w = (alpha, beta, t, (r - u) / (v - u), (s - u) / (v - u), lam, mu, I - L / alpha, M - J / beta)
    assert all(0 < a < 1 for a in w[:5]) and min(w[5:]) > 0, w
    assert realize(w, hull) == pts
    return w


def validate(w):
    pts = realize(w)
    model = {"faces": faces, "vertices": {i: list(map(str, p)) for i, p in pts.items()}}
    report = verify(model, mode="strict")
    assert report["strict"] and report["genus"] == 1
    assert volume(pts) == Q(report["volume"])
    assert set(pts) - set(report["saddles"]) == set(HULL + ("012", "045"))


def test_generic(count):
    rand = random.Random(812)

    def draw(n):
        return Q(rand.randrange(1, n), n)

    for _ in range(count):
        w = [draw(32) for i in range(5)] + [draw(128) * 6 for i in range(4)]
        validate(w)
    print("strict rational tests (seed=812):", count)


def replace(w, **kw):
    d = dict(zip(fields, w))
    d.update({k: Q(v) for k, v in kw.items()})
    return tuple(d[f] for f in fields)


def make_limit(kind, w):
    more = {
        "extra-I": {"bI": 0},
        "extra-M": {"bM": 0},
        "flat-C": {"alpha": 1},
        "flat-D": {"beta": 1},
        "scale-A": {"lam": 0},
        "scale-B": {"mu": 0},
        "touch-D": {"t": 0},
        "touch-C": {"t": 1},
        "free-U": {"p": 1, "t": 0, "bM": 0},
        "free-T": {"h": 0, "t": 1, "bI": 0},
    }
    return replace(w, **more[kind])


def path(kind, tau):
    return replace(
        REG,
        **{
            "extra-I": {"bI": tau},
            "extra-M": {"bM": tau},
            "flat-C": {"alpha": 1 - tau},
            "flat-D": {"beta": 1 - tau},
            "scale-A": {"lam": tau},
            "scale-B": {"mu": tau},
            "touch-D": {"t": tau},
            "touch-C": {"t": 1 - tau},
            "free-U": {"p": 1 - tau, "t": tau**2, "bM": 3 * tau},
            "free-T": {"h": tau, "t": 1 - tau**2, "bI": 3 * tau},
        }[kind],
    )


def interior(points, name, a, b):
    v = sub(points[name], points[a])
    w = sub(points[b], points[a])
    assert cross(v, w) == (0, 0, 0) and 0 < dot(w, v) < dot(w, w), (name, a, b)


def deficit(pts, key):
    vs = [sub(pts[z], pts[key]) for z in pts if len(set(z) & set(key)) == 2]
    assert len(vs) == 3
    return 2 * math.pi - sum(
        math.atan2(math.sqrt(dot(cross(u, v), cross(u, v))), dot(u, v))
        for u, v in combinations(vs, 2)
    )


def C(pts):
    total = sum(deficit(pts, name) for name in HULL)
    return total / (total + sum(deficit(pts, name) for name in ("012", "045")))


def improve(kind, w):
    if kind == "flat-C" or kind == "flat-D":
        g = params(w)[2]
        end = g(1) if kind == "flat-C" else g(0)
        # Homothety about D (or C), factor 9/10.
        return replace(w, lam=9 * w[5] / (10 + end * w[5]), mu=9 * w[6] / (10 + end * w[6]))
    if kind == "scale-A":
        return replace(w, mu=w[6] * Q(9, 10))
    if kind == "scale-B":
        return replace(w, lam=w[5] * Q(9, 10))
    if kind in ("extra-M", "touch-C", "free-T"):
        return replace(w, bM=w[8] + Q(1, 10))
    return replace(w, bI=w[7] + Q(1, 10))


def metric_check(pts):
    ratios = check_size(pts, faces, volume(pts))
    assert all(type(v) is Q for v in ratios)
    assert all(v > h * h for v, h in zip(ratios, (Q(1, 50), Q(1, 100), Q(1, 100))))
    return ratios


def test_limits():
    for kind in (
        "extra-I",
        "extra-M",
        "flat-C",
        "flat-D",
        "scale-A",
        "scale-B",
        "touch-D",
        "touch-C",
        "free-U",
        "free-T",
    ):
        w = make_limit(kind, REG)
        assert w == path(kind, Q(0))
        pts = realize(w)
        ratios = metric_check(pts)
        if kind == "extra-I":
            interior(pts, "136", "235", "023")
        if kind == "extra-M":
            interior(pts, "346", "256", "056")
        if kind in ("touch-D", "free-U"):
            interior(pts, "045", "256", "056")
            interior(pts, "016", "145", "135")
        if kind in ("touch-C", "free-T"):
            interior(pts, "012", "235", "023")
            interior(pts, "034", "124", "246")
        if kind == "free-U":
            interior(pts, "034", "023", "045")
        if kind == "free-T":
            interior(pts, "016", "056", "012")
        for tau in (Q(1, 100), Q(1, 10000), Q(1, 1000000)):
            wt = path(kind, tau)
            validate(wt)
            moved = realize(wt)
            metric_check(moved)
            err = max(abs(x - y) for k in pts for x, y in zip(pts[k], moved[k]))
            assert err < 12 * tau, (kind, err, tau)
        nxt = realize(improve(kind, w))
        gain = C(nxt) - C(pts)
        assert gain > 1e-8
        print(
            kind,
            "strict thresholds OK",
            *(round(math.sqrt(v), 8) for v in ratios),
            "C gain (float diagnostic)",
            round(gain, 8),
        )


if __name__ == "__main__":
    counts = Counter(
        sum(set(t) <= set(p) for t in base["vertices"]) for p in combinations("0123456", 4)
    )
    assert counts == {1: 14, 2: 21}
    print("quadruples by number of vertex triples", counts)
    rows = (
        (0, 0, 1, 0),
        (6, 0, 2, 6),
        (0, 2, -1, 6),
        (-2, 2, -3, 6),
        (-6, 0, 2, 6),
        (0, -2, -1, 6),
        (2, -2, -3, 6),
    )
    for name, equations in (("reference", rows), ("candidate", CANDIDATE)):
        w = recover(equations)
        print(name, "exact 14-vertex roundtrip", *(round(float(x), 8) for x in w))
    test_generic(30)
    test_limits()
