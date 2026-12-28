"""Independent Bernstein-box and limiting-angle check of the 09.6 upper bound.
Run through replay.py. Standard library.
The shared angle routine only encloses three constants by rational inequalities.
"""

import json
from fractions import Fraction as Q
from itertools import combinations as choose
from itertools import product
from pathlib import Path

from experiments.evolution.concentration import PI_HI, PI_LO, angle
from experiments.surfaces.verify import MODELS, det, load, verify

if not __debug__:
    raise RuntimeError("Run without -O")

HOME = Path(__file__).resolve().parent
MODEL = load(MODELS / "mizhaev.json")
CERT = json.loads(
    (HOME.parent / "energy" / "mizhaev-upper.json").read_text(encoding="utf-8-sig")
)
B = 10**10
ZERO = Q(0)


def tan_enclosure(t, n):
    a, b = Q(n, B), Q(n + 1, B)
    assert angle((1, a, 0), (1, 0, 0))[1] < t * PI_LO / 44
    assert angle((1, b, 0), (1, 0, 0))[0] > t * PI_HI / 44
    return a, b


def box():
    t0, t1 = tan_enclosure(1, 715214115)
    a0, a1 = tan_enclosure(15, 18313632660)
    b0, b1 = tan_enclosure(16, 21896945629)
    q0, q1 = Q(20908889, 10**8), Q(20908890, 10**8)
    k0, k1 = Q(86459563, 10**8), Q(86459564, 10**8)
    assert q0 < a0 / (4 * b1) < a1 / (4 * b0) < q1
    assert k0 < 1 / (1 + t1 * b1) < 1 / (1 + t0 * b0) < k1
    return (q0, q1), (k0, k1)


def family(e, q, k):
    # Rows (normal,-rhs) in affine coordinates, followed by the horizon.
    p = Q(3, 4)
    d = -1 + 9 * q / 4
    f = 1 - 7 * e / 5
    return [
        (-p, q, 1, d),
        (p, -q, 1, d),
        (1, 0, 1, -1),
        (-1, 0, 1, -1),
        (0, 1, 1, 1),
        (0, -1, 1, 1),
        (k * e**2, 1 - e, 1, f),
        (-k * e**2, e - 1, 1, f),
        (0, 0, 0, 1),
    ]


def reference():
    raw = verify(MODEL)["planes"]
    normals, signs = [], []
    for label in MODEL["faces"]:
        a, b, c, d = raw[label]
        # (X,Y,W) = (78P,-78Q,234Z).
        scaled = (78 * a, -78 * b, 234 * c, -d)
        signs.append(1 if c > 0 else -1)
        normals.append(tuple(Q(x, scaled[2]) for x in scaled))
    assert signs == [-1, -1, 1, 1, -1, -1, 1, 1]
    return normals + [(0, 0, 0, 1)]


def bracket(A, t):
    a, b, c, d = (A[i] for i in t)
    return (
        -a[3] * det(b[:3], c[:3], d[:3])
        + b[3] * det(a[:3], c[:3], d[:3])
        - c[3] * det(a[:3], b[:3], d[:3])
        + d[3] * det(a[:3], b[:3], c[:3])
    )


def bernstein_cubic(samples):
    u, v, w, x = samples
    a = 27 * v - 8 * u - x
    b = 27 * w - u - 8 * x
    return (u, (2 * a - b) / 18, (2 * b - a) / 18, x)


def bernstein_quadratic(samples):
    u, v, w = samples
    return (u, 2 * v - (u + w) / 2, w)


def run_box():
    (q0, q1), (k0, k1) = box()
    ref = reference()
    # Determinants have multidegree at most (3,2,1) in (e,q,k).
    # In a selected minor, k occurs only in column 0. Columns 1 and 3
    # depend affinely on q. Only two rows (6 and 7) involve e. Selecting
    # the quadratic entry of one leaves at most a linear term from the other.
    samples = {
        (i, j, h): family(Q(i, 3000), q0 + (q1 - q0) * j / 2, k)
        for i, j in product(range(4), range(3))
        for h, k in enumerate((k0, k1))
    }
    signs = ""
    margins = []
    for t in choose(range(9), 4):
        value = bracket(ref, t)
        assert value
        s = 1 if value > 0 else -1
        signs += "+" if s > 0 else "-"
        # Original author's four-row brackets use +rhs, not -rhs.
        code = "".join(map(str, t[:3] if t[3] == 8 else t))
        assert CERT["signs"][code]["sign"] == (s if t[3] == 8 else -s)
        for h in range(2):
            cols = [
                bernstein_cubic([s * Q(bracket(samples[i, j, h], t)) for i in range(4)])
                for j in range(3)
            ]
            coeffs = [bernstein_quadratic(row) for row in zip(*cols)]
            assert min(min(row) for row in coeffs) >= 0
            assert min(coeffs[-1]) > 0
            margins.extend(coeffs[-1])
    assert len(signs) == 126
    return signs, min(margins)


def limiting_angles():
    # Directions in pi/44, measured from positive w toward positive y.
    # H_j-H_i with i<j. Reverse by adding 44. Distinct asymptotic scales
    # matter for 46 and 57. Here 46 = eta-pi and 57 = -eta.
    def direction(i, j):
        if i > j:
            return direction(j, i) + 44
        if i < 4 and j >= 4:
            return 16 if j % 2 == 0 else 28
        return {
            (0, 1): 0,
            (0, 3): 15,
            (1, 2): 29,
            (2, 3): 44,
            (4, 5): 44,
            (6, 7): 44,
            (4, 6): -21,
            (5, 7): -23,
        }[i, j]

    # Convert raw affine row orientations to signs of the x component
    # after substitution. A global inversion is immaterial.
    same = [-1, 1, -1, 1, 1, -1, -1, 1]
    limits = []
    for v in range(1, 25):
        t = [i for i, f in enumerate(MODEL["faces"].values()) if str(v) in f]
        assert len(t) == 3
        if len(set(same[i] for i in t)) == 1:
            limits.append(0)
            continue
        (lone,) = [i for i in t if sum(same[i] == same[j] for j in t) == 1]
        a, b = [direction(lone, j) for j in t if j != lone]
        limits.append(abs((a - b + 44) % 88 - 44))
    assert limits == CERT["limit"]
    assert sum(Q(a, 44) ** 2 for a in limits) == Q(61, 11)
    assert (
        sum((a if j in (5, 8, 20, 24) else -a) for j, a in enumerate(limits, 1))
        == -4 * 44
    )
    return limits


if __name__ == "__main__":
    signs, margin = run_box()
    profile = limiting_angles()
    result = dict(
        normalized_upper="61/11",
        box_signs_minus_rhs=signs,
        min_boundary_bernstein_coefficient=str(margin),
        limit=profile,
        denominator=44,
    )
    (HOME / "upper-audit.json").write_bytes(
        (json.dumps(result, indent=2) + "\n").encode()
    )
    print(result)
