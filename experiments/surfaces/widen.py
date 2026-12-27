"""Affine bounds for the three reference models. Proof in docs/08-surfaces.md."""

import math
from fractions import Fraction as Q
from itertools import product

from .verify import EXAMPLES, MODELS, coordinates, dot, load, radians, require, sub, verify


def rays(model):
    points, _ = coordinates(model)
    result = {}
    for cut in verify(model)["cuts"]:
        f, v = cut["face"], cut["vertex"]
        cycle = model["faces"][f]
        i = cycle.index(v)
        vectors = []
        for u in (cycle[i-1], cycle[(i+1) % len(cycle)]):
            vec = sub(points[u], points[v])
            vectors.append(tuple(x//math.gcd(*vec) for x in vec))
        result[f, v] = tuple(vectors)
    return result


def score(pair, gram):
    """Signed square of the cosine for a diagonal Gram matrix."""
    a, b = pair
    au = tuple(x*y for x, y in zip(a, gram))
    bu = tuple(x*y for x, y in zip(b, gram))
    d = dot(au, b)
    return Q(d*abs(d), dot(au, a)*dot(bu, b))


def grid(corners):
    best = {}
    for d in product(range(1, 17), repeat=3):
        if math.gcd(*d) != 1:
            continue
        gram = tuple(x*x for x in d)
        worst = max(score(pair, gram) for pair in corners.values())
        ratio = Q(max(d), min(d))
        for limit in (1, 2, 4, 16):
            if ratio <= limit:
                candidate = (worst, ratio, d)
                if limit not in best or candidate < best[limit]:
                    best[limit] = candidate
    return best


def symmetry(corners, action):
    """Only symmetry of the multiset of ray pairs is needed for averaging."""
    def sorted_pairs(fn):
        return sorted(sorted(map(fn, pair)) for pair in corners.values())
    require(sorted_pairs(action) == sorted_pairs(tuple), "broken symmetry")


def szilassi(corners):
    symmetry(corners, lambda v: (-v[0], -v[1], v[2]))
    require(corners["1", "016"] == ((0, 1, 0), (2, 11, -6)), "016")
    require(corners["2", "023"] == ((2, -1, -2), (1, 0, 0)), "023")
    kinds = [(a[2]*b[2], dot(a, b)) for a, b in corners.values()]
    require(sum(z == 0 and d > 0 for z, d in kinds) == 6, "acute")
    require(sum(z < 0 and d < 0 for z, d in kinds) == 2, "obtuse")


def mizhaev(corners):
    symmetry(corners, lambda v: (v[1], -v[0], -v[2]))
    # Coefficients of numerator and norm squares of the two active orbits.
    rows = []
    for a, b in corners.values():
        u, v = a[:2], b[:2]
        p, q = dot(u, v), a[2]*b[2]
        if p < 0 and q <= 0:
            continue
        lengths = sorted(((dot(u, u), a[2]**2), (dot(v, v), b[2]**2)))
        rows.append((p, q, *lengths[0], *lengths[1]))
    f = (110, 315, 100, 225, 130, 441)
    g = (40, 63, 10, 9, 170, 441)
    require(sorted(rows) == sorted([f, g]*4), "active orbits")
    for record, derivative in [(f, (-121500, -1275750)), (g, (23400, -56700))]:
        p, q, a, b, c, d = record
        require((p*(a*d+b*c)-2*q*a*c, 2*p*b*d-q*(a*d+b*c)) == derivative, "derivative")

    def difference(x):
        gram = (x, x, 1)
        return score(corners["F1", "2"], gram) - score(corners["F3", "9"], gram)

    lo, hi = Q(35), Q(36)
    require(difference(lo) > 0 > difference(hi), "root bracket")
    for _ in range(60):
        mid = (lo+hi)/2
        if difference(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


def rost_vigh(corners):
    symmetry(corners, lambda v: (-v[0], -v[1], v[2]))
    symmetry(corners, lambda v: (v[0], -v[1], -v[2]))
    boundary = (Q(391, 100), 0, 1)
    target = Q(23, 40)
    require(max(score(pair, boundary) for pair in corners.values()) == target,
            "wrong limiting angle")
    # Linear upper bounds on cos(alpha) times the geometric mean.
    for key, factor, expected in [
        (("B1", "20"), 80, (-100, 239, 391)),
        (("A1", "13"), 40, (2900, -1331, -11339)),
    ]:
        a, b = corners[key]
        require(score((a, b), boundary) == target, "inactive constraint")
        s, t, u = (dot(boundary, [x*y for x, y in zip(p, q)])
                   for p, q in ((a, b), (a, a), (b, b)))
        row = tuple(factor*(x*y-s/2*(x*x/t+y*y/u)) for x, y in zip(a, b))
        require(row == expected, "wrong supporting inequality")
    return target


def main():
    for name in EXAMPLES[1:]:
        model = load(MODELS / f"{name}.json")
        corners = rays(model)
        for limit, (worst, _, scale) in grid(corners).items():
            # Recheck the winning transformations as full embedded surfaces.
            scaled = {v: [str(Q(x)*s) for x, s in zip(p, scale)]
                      for v, p in model["vertices"].items()}
            report = verify(dict(vertices=scaled, faces=model["faces"]))
            require(abs(report["minOpening"] - math.degrees(radians(worst))) < 1e-10,
                    "inconsistent angle")
            print(f"{name} ratio<={limit}: {scale} min_deg={report['minOpening']:.9f}")
        if name == "szilassi":
            szilassi(corners)
            print("  affine supremum 90 deg (not attained)")
        elif name == "mizhaev":
            lo, hi = mizhaev(corners)
            angle = math.degrees(radians(score(corners["F1", "2"], (lo, lo, 1))))
            print(f"  affine maximum {angle:.9f} deg, {lo} < x < {hi}")
        else:
            angle = math.degrees(radians(rost_vigh(corners)))
            print(f"  affine supremum {angle:.9f} deg (not attained)")


if __name__ == "__main__":
    main()
