"""Independent 09.6 lower-bound check by weighted cone coverage.
No cone over a simplicial chain, degree computation or external library.
Uses two local exact controls, integers and rational arithmetic.
"""

import json
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations as choose
from itertools import permutations

from formula import HERE, TYPES, data

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
CLAIMS = {
    "mizhaev": (
        24,
        15,
        (
            1,
            7,
            1,
            7,
            14,
            22,
            1,
            14,
            22,
            7,
            22,
            1,
            1,
            1,
            7,
            22,
            1,
            7,
            7,
            14,
            1,
            7,
            7,
            14,
        ),
        ("027", "056", "136", "147"),
        Q(65, 12),
    ),
    "rost-vigh": (
        14,
        8,
        (8, 8, 8, 8, 1, 1, 1, 1, 0, 0, 0, 0, 4, 4, 4, 4, 13, 13, 13, 13, 4, 4, 4, 4),
        ("034", "037", "156", "256"),
        Q(38, 7),
    ),
}


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def triple(x, y, z):
    a, b, c = x
    d, e, f = y
    g, h, i = z
    return a * (e * i - f * h) + b * (f * g - d * i) + c * (d * h - e * g)


def sign(x):
    assert x
    return 1 if x > 0 else -1


def lab(t):
    return "".join(map(str, t))


def oriented(key):
    faces, tri, x = data(key)
    raw = {}
    for i, face in enumerate(faces):
        for v, w in zip(face, face[1:] + face[:1]):
            raw[i, v, w] = 1
            raw[i, w, v] = -1
    # Propagate orientation from face 0 directly across one edge per face.
    multiplier = [1]
    for i in range(1, 8):
        signs = {
            -raw[0, v, w] * raw[i, v, w]
            for j, v, w in raw
            if j == 0 and (i, v, w) in raw
        }
        assert len(signs) == 1
        multiplier.append(signs.pop())
    for i, v, w in raw:
        assert sum(multiplier[j] * raw.get((j, v, w), 0) for j in range(8)) == 0
    N = []
    for i, face in enumerate(faces):
        c = face if multiplier[i] == 1 else face[::-1]
        normal = tuple(
            sum(
                x[u][(a + 1) % 3] * x[v][(a + 2) % 3]
                - x[u][(a + 2) % 3] * x[v][(a + 1) % 3]
                for u, v in zip(c, c[1:] + c[:1])
            )
            for a in range(3)
        )
        N.append(normal)
    return tri, N


def check(key, source):
    d, w, g, extra, L = CLAIMS[key]
    tri, N = oriented(key)
    coeff = {t: g[v - 1] for v, t in tri.items()}
    for label in extra:
        t = tuple(map(int, label))
        coeff[t] = coeff.get(t, 0) - w
    F = range(8)
    C = {t: sign(triple(*(N[i] for i in t))) for t in permutations(F, 3)}
    # Full list of comparison signs agrees up to simultaneous orientation.
    assert len({C[t] * source["signs"][lab(t)] for t in choose(F, 3)}) == 1
    assert (
        source["numerator"],
        source["denominator"],
        source["slack_weight"],
        source["slack_labels"],
    ) == (list(g), d, w, list(extra))
    assert Q(source["lower"]) == L
    assert [lab(t) for t in tri.values()] == source["triples"]
    jumps = {}
    for i, j in choose(F, 2):
        jumps[i, j] = sum(
            coeff.get(tuple(sorted((i, j, k))), 0) * C[i, j, k]
            for k in F
            if k not in (i, j)
        )
    assert len(jumps) == 28 and all(x == 0 for x in jumps.values())
    # Test the resulting integer on all 672 symbolic rays
    # +/- (n_p + e n_q + e^2 n_r), e -> 0+, after all 8P3 ordered bases.
    covers = Counter()
    for basis in permutations(F, 3):
        at_pair = {
            (i, j): next(C[i, j, h] for h in basis if h not in (i, j))
            for i, j in permutations(F, 2)
        }
        for overall_sign in [1, -1]:
            total = 0
            for (i, j, k), weight in coeff.items():
                target = C[i, j, k] * overall_sign
                if at_pair[i, j] == at_pair[j, k] == at_pair[k, i] == target:
                    total += weight
            covers[total] += 1
    assert len(covers) == 1
    multiplicity = next(iter(covers))
    square = sum(b * b for b in g)
    assert Q(square, d * d) == L and Q(square, d) == 2 * multiplicity
    return dict(
        model=key,
        pair_jumps_verified=len(jumps),
        symbolic_rays=sum(covers.values()),
        multiplicity=multiplicity,
        squared_norm=square,
        linear_identity=2 * multiplicity,
        slack_factor=str(Q(2 * w, d)),
        lower=str(L),
    )


def main():
    lower = HERE.parent / "energy" / "lower.json"
    source = json.loads(lower.read_text(encoding="utf-8"))
    result = [check(key, source[key]) for key in TYPES]
    report = {"rows": result, "source_sha256": sha256(lower.read_bytes()).hexdigest()}
    print(json.dumps(report, indent=2))
    (HERE / "audit_lower.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    main()
