"""One exact projective family for branch 08, with diameter-normalized thresholds.

All inputs below are rational. No optimization or third-party packages are used.
Run from the repository root with python -B -m experiments.evolution.projective.
"""

from fractions import Fraction as Q
from itertools import combinations
from math import ceil, floor

from experiments.evolution.concentration import (
    HULL,
    INNER,
    PI_HI,
    PI_LO,
    angle,
    check_size,
    concentration,
    square,
)
from experiments.surfaces.verify import (
    MODELS,
    cross,
    det,
    dot,
    load,
    require,
    sub,
)

# A=124, B=145, C=235, D=256 are fixed throughout the family.
X, Y, Z, H = map(
    Q,
    (
        ".1878877251340107",
        ".9955774960725014",
        ".4933564213972777",
        ".8647392625248742",
    ),
)
A = (Q(0), Q(0), Q(0))
B = (X, Q(0), Q(0))
C = (X / 2, Y, Q(0))
D = (X / 2, Z, H)
K, G, ALPHA, BETA, P, N, I, J = map(
    Q,
    (
        "305.8821002882285315",
        "11.2060964550542701",
        "12.7355585184285544",
        "14977.0168176658496585",
        ".7702122555548328",
        "624.0423674029036466",
        "1.5880856230476512",
        ".0416666666666732",
    ),
)
T = Q(2, 10**20)

# Rows act on homogeneous coordinates [a,b,c,w]. The physical barycentric
# coordinates at parameter t are proportional to [a,b,c,t*w].
ROWS = (
    (1, K, -G, -1),
    (0, 0, -ALPHA, 1),
    (0, 1, 0, 0),
    (-P, -N, 0, 1),
    (0, 0, -BETA, 1),
    (1, 0, 0, 0),
    (-I, -J, 1, 0),
)


def weights(label):
    """Cofactors give a rational projective intersection of three planes."""
    rows = [ROWS[int(f)] for f in label]
    signed = [(-1) ** k * det(*(r[:k] + r[k + 1 :] for r in rows)) for k in range(4)]
    if label == "256":
        require(not any(signed[:3]) and signed[3] != 0, "wrong apex")
        return (Q(0), Q(0), Q(0), Q(1))
    total = sum(signed[:3])
    require(total != 0, "point outside affine chart")
    u = tuple(Q(x, total) for x in signed)
    require(min(u) >= 0, "outside tetrahedron")
    return u


def point(label, t):
    if label == "256":
        return D
    a, b, c, w = weights(label)
    return tuple(
        (a * x + b * y + c * z + t * w * d) / (1 + t * w) for x, y, z, d in zip(A, B, C, D)
    )


def configuration(t):
    base = load(MODELS / "szilassi.json")
    return {s: point(s, t) for s in base["vertices"]}, base["faces"]


def family():
    """Strictness at T transports projectively to every 0 < t <= T.

    At parameter t a non-apex point is (X0 + t*w*D)/(1+t*w).
    Its displacement from the point at T is at most rho times the diameter.
    Lengths thus change by at most 2*rho. For area vectors telescope the
    six cross products divided by 2. For volume telescope 7*4 determinants
    of the oriented fan triangles divided by 6. With origin A and fixed
    diameter all vectors have norm at most one in diameter units.
    """
    pts, faces = configuration(T)
    bound, volume = concentration(pts, faces)
    ratios = check_size(pts, faces, volume)
    require([pts[s] for s in HULL] == [A, B, C, D], "wrong fixed hull")
    max_w = max(weights(s)[3] for s in pts if s != "256")
    rho = T * max_w / (1 + T * max_w)
    require(len(faces) == 7 and all(len(f) == 6 for f in faces.values()), "wrong arities")
    for value, minimum, factor in zip(ratios, (Q(1, 50), Q(1, 100), Q(1, 100)), (2, 6, 14)):
        require(value > (minimum + factor * rho) ** 2, "insufficient uniform slack")
    return bound, ratios, rho


def limit():
    """Limit of the six positive defects, not a certificate of a strict surface at zero."""
    pts, _ = configuration(Q(0))
    defects = {}
    for i in HULL + INNER:
        rays = [sub(pts[j], pts[i]) for j in pts if len(set(j) & set(i)) == 2]
        require(len(rays) == 3 and all(square(v) > 0 for v in rays), "invalid limit ray")
        angles = []
        for u, v in combinations(rays, 2):
            if square(cross(u, v)):
                angles.append(angle(u, v))
            else:
                angles.append((Q(0), Q(0)) if dot(u, v) > 0 else (PI_LO, PI_HI))
        lo = 2 * PI_LO - sum(b for _, b in angles)
        hi = 2 * PI_HI - sum(a for a, _ in angles)
        if i == "045":
            x, y = sub(B, pts[i]), sub(pts["056"], pts[i])
            require(square(cross(x, y)) == 0 and dot(x, y) < 0, "missing opposite rays")
            lo = hi = Q(0)
        else:
            require(lo > 0, "unexpected zero limiting defect")
        defects[i] = (lo, hi)
    h0, h1 = (sum(defects[i][k] for i in HULL) for k in range(2))
    p0, p1 = defects["012"]
    return (h0 / (h0 + p1), h1 / (h1 + p0)), defects


def show(bounds):
    return floor(bounds[0] * 10**17), ceil(bounds[1] * 10**17)


def main():
    bound, ratios, rho = family()
    lim, defects = limit()
    print("C(T) times 10^17 in", show(bound))
    print("C(0+) times 10^17 in", show(lim))
    print("Size ratios at T", *(float(z) ** 0.5 for z in ratios))
    print("Uniform displacement bound", float(rho))
    for k, v in defects.items():
        print(k, show(v))


if __name__ == "__main__":
    main()
