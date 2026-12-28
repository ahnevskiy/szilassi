"""Exact lower-bound certificate for note 51. Run through replay.py.
The 24 vertex positions and the angle orientation come from the reference files.
Universality of the sign pattern is the separate lemma of 09.1/09.2.
"""

import json
from collections import defaultdict
from fractions import Fraction
from itertools import combinations as choose
from itertools import product
from pathlib import Path

from experiments.surfaces.verify import (
    MODELS,
    coordinates,
    cross,
    det,
    dot,
    face_plane,
    load,
    sub,
    verify,
)

DATA = {
    "mizhaev": (
        24,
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
        15,
        ("027", "056", "136", "147"),
    ),
    "rost-vigh": (
        14,
        (8,) * 4 + (1,) * 4 + (0,) * 4 + (4,) * 4 + (13,) * 4 + (4,) * 4,
        8,
        ("034", "037", "156", "256"),
    ),
}
T = list(choose(range(8), 3))


def sign(x):
    return int(x > 0) - int(x < 0)


def lab(t):
    return "".join(map(str, t))


def reference(name):
    model = load(MODELS / (name + ".json"))
    P, scale = coordinates(model)
    validated = verify(model)
    labels = sorted(validated["faces"])
    faces = [validated["faces"][s] for s in labels]
    planes = [face_plane(s, f, P) for s, f in zip(labels, faces)]
    N = [n for n, d in planes]
    V = [str(i + 1) for i in range(24)]
    triples = [tuple(i for i, f in enumerate(faces) if v in f) for v in V]
    C = {t: sign(det(*(N[j] for j in t))) for t in T}
    assert all(C.values())
    S = [[sign(dot(n, P[v]) - d) for n, d in planes] for v in V]
    reflex = []
    for v, t in zip(V, triples):
        assert (
            len(t) == 3 and tuple(j for j, k in enumerate(S[int(v) - 1]) if not k) == t
        )
        r = []
        for i in t:
            f = faces[i]
            k = f.index(v)
            a, b = P[f[k - 1]], P[f[(k + 1) % len(f)]]
            turn = sign(dot(cross(sub(a, P[v]), sub(b, P[v])), N[i]))
            assert turn
            if turn > 0:
                r.append(i)
        assert len(r) <= 1
        reflex.append(r)
    assert sum(map(len, reflex)) == 20
    return C, S, triples, reflex


def close_signs(C, S, triples):
    # For a generic realization. A small perturbation preserves every vertex sign.
    D = {t: C[t] for t in triples}
    log = []
    while len(D) < 56:
        old = len(D)
        for q in choose(range(8), 4):
            ts = [q[:j] + q[j + 1 :] for j in range(4)]
            candidates = []
            for signs in product((-1, 1), repeat=4):
                if any(
                    t in D and signs[j] != (-1) ** j * D[t] for j, t in enumerate(ts)
                ):
                    continue
                rows = [[x * s[i] for x, i in zip(signs, q)] for s in S]
                if not (
                    any(min(row) >= 0 for row in rows)
                    and any(max(row) <= 0 for row in rows)
                ):
                    candidates.append(signs)
            assert candidates
            for j, t in enumerate(ts):
                if t in D:
                    continue
                vals = {(-1) ** j * x[j] for x in candidates}
                if len(vals) == 1:
                    D[t] = vals.pop()
                    assert D[t] == C[t]
                    log.append((lab(q), lab(t), D[t]))
        if len(D) == old:
            break
    return D, log


def certificate(name):
    C, S, triples, reflex = reference(name)
    D, log = close_signs(C, S, triples)
    print(name, len(D), "forced by affine sign rules")
    assert D == C
    den, g, w, aux = DATA[name]
    c = defaultdict(int)
    for t, b in zip(triples, g):
        c[t] += b
    for s in aux:
        c[tuple(map(int, s))] -= w
    boundary = defaultdict(int)
    for t, b in c.items():
        for j in range(3):
            boundary[t[:j] + t[j + 1 :]] += (-1) ** j * b * C[t]
    assert not any(boundary.values())
    degrees = []
    for apex in range(8):
        contained = {}
        for t, b in c.items():
            if apex in t or not b:
                continue
            q = tuple(sorted((apex,) + t))
            if len({(-1) ** j * C[q[:j] + q[j + 1 :]] for j in range(4)}) == 1:
                contained[lab(t)] = b
        degrees.append(contained)
    sq = sum(x * x for x in g)
    assert all(2 * sum(q.values()) * den == sq for q in degrees)
    print(
        "apex 0",
        degrees[0],
        "g dot k minus slack",
        sq // den,
        "optimum lower bound E/(4pi^2)",
        Fraction(sq, den**2),
    )
    print("signs", "".join("+" if C[t] == 1 else "-" for t in T))
    return dict(
        face_order="sorted",
        signs={lab(t): C[t] for t in T},
        triples=list(map(lab, triples)),
        reflex=reflex,
        propagation=log,
        numerator=g,
        denominator=den,
        slack_weight=w,
        slack_labels=aux,
        apex_contributions=degrees,
        lower=str(Fraction(sq, den**2)),
    )


if __name__ == "__main__":
    data = {name: certificate(name) for name in DATA}
    (Path(__file__).parent / "lower.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf8", newline="\n"
    )
