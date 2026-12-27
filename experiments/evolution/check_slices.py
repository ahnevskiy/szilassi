"""Sanity checks for the section and defect estimates in docs/19-curvature-slices.md.

All incidence, section, volume, squared-length and product tests use fractions.
Angular comparisons at the end of each run are numerical diagnostics only.
Run python -B -m experiments.evolution.check_slices. No third-party libraries are used.
"""

import math
from fractions import Fraction as Q
from itertools import combinations, product

from experiments.surfaces.verify import (
    MODELS,
    cross,
    det,
    dot,
    load,
    pairs,
    require,
    sub,
    verify,
)

HULL = ("124", "145", "235", "256")
FACES = load(MODELS / "szilassi.json")["faces"]
EDGES = {tuple(sorted(edge)) for face in FACES.values() for edge in pairs(face)}
SWAP = str.maketrans("123456", "456123")


def label_swap(label):
    return "".join(sorted(label.translate(SWAP)))


def lerp(a, b, q):
    return tuple((1 - q) * x + q * y for x, y in zip(a, b))


def square(x):
    return dot(x, x)


def solve_rows(rows):
    """Homogeneous coordinates by signed 3 by 3 minors."""
    out = {}
    for vertex in sorted({v for face in FACES.values() for v in face}):
        tri = [rows[int(ch)] for ch in vertex]
        nums = [(-1) ** k * det(*(r[:k] + r[k + 1 :] for r in tri)) for k in range(4)]
        total = sum(nums)
        require(total != 0, "vertex at infinity")
        out[vertex] = tuple(Q(t, total) for t in nums)
        require(min(out[vertex]) >= 0, "vertex outside tetrahedron")
    return out


def prepare(k, gamma, delta, u, v):
    """Construct seven rational planes, then use the labeling with k <= 1."""
    r, sigma = (2 * u + v) / 3, (u + 2 * v) / 3

    def f(q):
        return gamma * (1 - q) + delta * q

    ell = r / f(r)
    j = k * (1 - sigma) / f(sigma)
    i = 2 * ell * (1 - u) / u
    m = 2 * j * v / (1 - v)
    weights = solve_rows(
        [
            (1, k, -gamma, -delta),
            (0, 0, -u, 1 - u),
            (0, 1, 0, 0),
            (-ell, -m, 0, 1),
            (0, 0, -v, 1 - v),
            (1, 0, 0, 0),
            (-i, -j, 1, 0),
        ]
    )
    if k > 1:
        weights = {label_swap(name): (b, a, d, c) for name, (a, b, c, d) in weights.items()}
        k, gamma, delta = 1 / k, delta / k, gamma / k
        u, v = 1 - v, 1 - u
        ell, m, i, j = j, i, m, ell
    return weights, (k, gamma, delta, u, v, ell, m, i, j)


def check_cut(weights, q, intercept_a, intercept_b, expected_edges):
    """Intersect all 21 segments with a plane d=q(c+d), keeping exact hits."""
    values = {key: d - q * (c + d) for key, (a, b, c, d) in weights.items()}
    require({v for v in values if not values[v]} == set(HULL[:2]), "section zero set")
    hits = {}
    for u, v in EDGES:
        a, b = values[u], values[v]
        if a * b < 0:
            hits[(u, v)] = lerp(weights[u], weights[v], a / (a - b))[:2]
    require(set(hits) == {tuple(sorted(edge)) for edge in expected_edges}, "crossing edges")
    require(
        set(hits.values()) == {(0, 0), (intercept_a, 0), (0, intercept_b)}, "triangular section"
    )


def sections(weights, params):
    k, gamma, delta, u, v, ell, m, i, j = params

    def low(q):
        return q / (q + ell), q / (q + m)

    def high(q):
        return (1 - q) / (1 - q + i), (1 - q) / (1 - q + j)

    for x in (Q(1, 3), Q(2, 3)):
        cut = u * x
        check_cut(weights, cut, *low(cut), (("235", "023"), ("235", "135"), ("235", "256")))
        cut = 1 - (1 - v) * x
        check_cut(weights, cut, *high(cut), (("256", "246"), ("256", "056"), ("256", "235")))

    alpha, beta = low(v)
    low_a, low_b = low(u)
    high_a, high_b = high(v)
    fv = gamma * (1 - v) + delta * v
    t = (k + fv) / (1 + fv)
    a0 = fv / (1 + fv)
    au, bu = weights["034"][:2]
    ay, by = weights["346"][:2]
    require(high_a < a0 and high_b * t < a0, "F6 intercepts at v")
    require(au + t * bu == a0 and ay + t * by < a0, "F0 at U and Y")
    require(au / alpha + bu / beta == ay / alpha + by / beta == 1, "F3 at U and Y")
    require(0 <= ay < au and t * beta < a0 < alpha, "order along UY")
    require(au / alpha == (a0 - t * beta) / (alpha - t * beta), "UY expression")
    require(low_a * low_b <= alpha * beta and high_a * high_b <= t, "outer bounds")
    cap = v - u + u * low_a * low_b + (1 - v) * high_a * high_b
    return t, cap, alpha, beta, (au - ay) / alpha


def sqrt_lower(x):
    scale = 10**12
    return Q(math.isqrt(x.numerator * scale**2 // x.denominator), scale)


def check(weights, params, hull):
    _k, _gamma, _delta, u, v, _ell, _m, _i, _j = params
    A, B, C, D = hull
    points = {p: tuple(dot(w, xyz) for xyz in zip(*hull)) for p, w in weights.items()}
    require(tuple(points[key] for key in HULL) == hull, "hull labels")
    report = verify(
        {"faces": FACES, "vertices": {key: list(map(str, pt)) for key, pt in points.items()}},
        mode="strict",
    )
    require(report["genus"] == 1 and report["strict"], "embedded torus")
    require(set(points) - set(report["saddles"]) == {*HULL, "012", "045"}, "defect signs")
    require(
        max(square(sub(a, b)) for a, b in combinations(points.values(), 2)) == 1, "unit diameter"
    )
    vol = Q(report["volume"])
    delta6 = abs(det(sub(B, A), sub(C, A), sub(D, A)))
    edge2 = min(square(sub(points[a], points[b])) for a, b in EDGES)
    dstar = min(6 * vol, Q(3, 50))
    e = min(sqrt_lower(edge2), dstar / 3)
    t, cap, alpha, beta, fraction = sections(weights, params)
    require(0 < e and e * e <= edge2, "edge threshold")
    require(6 * vol <= delta6 * cap, "volume by sections")
    require(square(sub(points["034"], points["346"])) <= fraction * fraction, "UY length")
    require(4 * e * (1 - e) * alpha * beta <= t, "UY area constraint")
    s = v - u
    require(cap <= s + (1 - s) * t / (4 * e * (1 - e)), "middle width bound")

    Wu, Wv = lerp(C, D, u), lerp(C, D, v)
    N = cross(sub(B, Wu), sub(A, Wu))
    Bv = cross(sub(A, Wv), sub(B, Wv))
    Cp = cross(sub(A, C), sub(D, C))
    Dp = cross(sub(B, C), sub(C, D))
    require(all(a + b + s * (c + d) == 0 for a, b, c, d in zip(N, Bv, Cp, Dp)), "normal sum")
    require(abs(det(N, Cp, Bv)) == s * delta6**2, "subtriangle determinant")
    rho2 = Q(3, 4)
    p2 = square(N) * square(Bv) * square(Cp) / rho2**3
    require(0 < p2 <= 1, "three normalized areas")
    if delta6 <= Q(1, 5):
        endpoint_areas = [square(cross(sub(y, x), sub(z, x))) for x, y, z in combinations(hull, 3)]
        for triple in combinations(endpoint_areas, 3):
            require(math.prod(triple) <= rho2 * (Q(1, 4) + delta6**2) ** 2, "area lemma")
        qstar = (1 + 4 * delta6**2) / 3
        require(p2 <= (1 - (1 - qstar) * s) ** 2, "interpolated areas")
    factor = 1 / (Q(3, 8) + 4 * dstar**2 / 3)
    lam, wstar = delta6 / dstar, delta6 * t / (dstar * e)
    if wstar < factor:
        right = factor * (1 - wstar / (4 * (1 - e)))
        require((lam * lam * s) ** 2 >= p2 * right**2, "combined width estimate")

    # The following comparisons use floating point for illustration only.
    kp, kq = (report["defects"][label] for label in ("012", "045"))
    rho = math.sqrt(rho2)
    require(
        kp + 1e-10 >= float(s * delta6**2) / (2 * rho**3 * math.sqrt(p2)), "triangle diagnostic"
    )
    rhs = (
        float(delta6) / rho
        if t >= Q(1, 2)
        else (2 * float(delta6 * t) / rho + float(1 - 2 * t) * kp)
    )
    require(kp + kq + 1e-10 >= rhs, "angular diagnostic")
    bound = float(factor * 2 * dstar * e) / rho
    require(kp + kq + 1e-10 >= bound, "final diagnostic")
    return (kp + kq) / bound


def main():
    hulls = (
        ((0, 0, 0), (1, 0, 0), (Q(1, 2), Q(1, 2), 0), (Q(1, 2), 0, Q(1, 2))),
        ((0, 0, 0), (1, 0, 0), (Q(1, 2), Q(1, 2), 0), (Q(3, 4), Q(1, 3), Q(1, 8))),
    )
    shapes = product(
        (Q(1, 100), Q(1), Q(50)),
        ((Q(1, 200), Q(1, 200)), (Q(1, 9), Q(2)), (Q(100), Q(1, 50))),
        (
            (Q(1, 4), Q(3, 4)),
            (Q(1, 100), Q(99, 100)),
            (Q(49, 100), Q(51, 100)),
            (Q(97, 100), Q(99, 100)),
        ),
    )
    ratios = []
    for k, (gamma, delta), (u, v) in shapes:
        weights, params = prepare(k, gamma, delta, u, v)
        for hull in hulls:
            ratios.append(check(weights, params, hull))
    print("Strict rational models checked:", len(ratios))
    print("Smallest diagnostic ratio to the bound:", min(ratios))


if __name__ == "__main__":
    main()
