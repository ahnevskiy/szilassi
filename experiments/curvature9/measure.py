"""Check all archived hits and both references for note 47. See replay.py."""

import csv
import hashlib
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

from experiments.blind.identify import identify
from experiments.evolution.concentration import PI_HI, PI_LO, angle, intersect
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

d = Path(__file__).resolve().parent
assert __debug__
names = {"mizhaev": "Мижаев V2", "rost-vigh": "Röst–Vígh"}


def source():
    def read(file, digest):
        data = (d / file).read_bytes()
        assert hashlib.sha256(data).hexdigest() == digest
        return json.loads(data)

    report = read(
        "complete8.json",
        "8639d9e00ad3cbdf5456227d03c29cd294c09f89db58790b03592768183466c9",
    )
    types = read(
        "types8.json",
        "78fa939764568f7fb034b9c859c155a462b6c94ff756997c18d19a4661ae1aa6",
    )
    assert [
        report[k] for k in ("seed", "faces", "bound", "start", "trials", "genus")
    ] == [2026122718, 8, 64, 10001, 10**9, -1]
    assert len(report["hits"]) == len(types) == len({t["trial"] for t in types}) == 43
    assert {t["trial"] for t in types} == {h["trial"] for h in report["hits"]}
    by_trial = {t["trial"]: t for t in types}
    cases = identify(report)[
        "cases"
    ]  # regenerates planes, validates contacts, all face bijections
    refs = {key: verify(load(MODELS / (key + ".json"))) for key in names}
    for key, v in refs.items():
        yield key, None, v, {i: i for i in v["vertices"]}
    for h, c in zip(report["hits"], cases, strict=True):
        trial = h["trial"]
        assert trial == c["trial"]
        (key,) = [name for name, perm in c["hitToReference"].items() if perm]
        assert (by_trial[trial]["type"], by_trial[trial]["genus"]) == (names[key], 3)
        p = c["hitToReference"][key][0]
        inverse = {frozenset(a): v for v, a in refs[key]["incidence"].items()}
        pts = {
            i: list(map(str, intersect(h["planes"], i)))
            for i in sorted(set().union(*h["faces"].values()))
        }
        lab = {v: inverse[frozenset(p[int(f)] for f in v)] for v in pts}
        yield (
            key,
            trial,
            verify(dict(vertices=pts, faces=h["faces"]), mode="broad"),
            lab,
        )


def hull(P):
    normals = {}
    for i, j, k in combinations(P, 3):
        n = cross(sub(P[j], P[i]), sub(P[k], P[i]))
        if not any(n):
            continue
        a = dot(n, P[i])
        distances = {t: dot(n, p) - a for t, p in P.items()}
        if min(distances.values()) < 0 < max(distances.values()):
            continue
        assert any(distances.values())
        normals[tuple(t for t, x in distances.items() if not x)] = n
    rank = {}
    for i in P:
        ns = [n for face, n in normals.items() if i in face]
        rank[i] = (
            3
            if any(det(*z) for z in combinations(ns, 3))
            else 2
            if any(any(cross(*z)) for z in combinations(ns, 2))
            else int(bool(ns))
        )
    H = sorted(i for i in P if rank[i] == 3)
    assert len(H) >= 4
    weights = {}
    if len(H) == 4:
        o, a, b, c = [P[i] for i in H]
        x, y, z = (sub(t, o) for t in (a, b, c))
        den = det(x, y, z)
        assert den and len(normals) == 4
        for i, p in P.items():
            w = sub(p, o)
            co = [Q(det(*args), den) for args in [(w, y, z), (x, w, z), (x, y, w)]]
            co.insert(0, 1 - sum(co))
            assert min(co) >= 0 and co.count(0) == rank[i]
            assert all(
                sum(co[t] * P[h][l] for t, h in enumerate(H)) == p[l] for l in range(3)
            )
            weights[i] = list(map(str, co))
    return H, rank, weights


def enc(bounds):
    return [str(x) for x in bounds]


def measure(key, trial, v, lab):
    assert (v["genus"], v["V"], v["E"], v["F"]) == (3, 24, 36, 8)
    assert v["saddleSignsExact"] and v["broad"] and set(v["arity"].values()) == {9}
    pts = {i: tuple(map(Q, c)) for i, c in v["vertices"].items()}
    unit = math.lcm(*(x.denominator for p in pts.values() for x in p))
    P = {i: tuple(int(x * unit) for x in p) for i, p in pts.items()}
    H, rank, weights = hull(P)
    parts = defaultdict(list)
    reflex = []
    for f, C in v["faces"].items():
        n = tuple(map(sum, zip(*(cross(P[i], P[j]) for i, j in pairs(C)))))
        assert any(n)
        for k, i in enumerate(C):
            u, w = (sub(P[C[t]], P[i]) for t in (k - 1, (k + 1) % len(C)))
            a, b = angle(u, w)
            turn = det(u, w, n)
            assert turn
            if turn > 0:
                a, b = 2 * PI_LO - b, 2 * PI_HI - a
                reflex.append((f, i))
            parts[i].append((a, b))
    assert set(reflex) == {(t["face"], t["vertex"]) for t in v["cuts"]}
    assert all(len(L) == 3 for L in parts.values())
    K = {
        i: (
            2 * PI_LO - sum(b for a, b in parts[i]),
            2 * PI_HI - sum(a for a, b in parts[i]),
        )
        for i in P
    }
    assert all(
        a <= b and (b < 0 or a > 0) and b - a < Q(1, 10**14) for a, b in K.values()
    )
    assert (
        sum(a for a, b in K.values()) <= -8 * PI_HI
        and sum(b for a, b in K.values()) >= -8 * PI_LO
    )
    pos = sorted(i for i in K if K[i][0] > 0)
    assert set(P) - set(pos) == set(v["saddles"])
    assert set(H) <= set(pos)
    total = tuple(sum(K[i][j] for i in pos) for j in (0, 1))
    top = tuple(sum(sorted((K[i][j] for i in pos), reverse=True)[:4]) for j in (0, 1))
    extreme = tuple(sum(K[i][j] for i in H) for j in (0, 1))

    def ratio(U):
        if U == total:
            return ["1", "1"]
        return enc((U[0] / total[1], min(1, U[1] / total[0])))

    E = tuple(sum(sorted((a * a, b * b))[j] for a, b in K.values()) for j in (0, 1))
    return dict(
        type=key,
        trial=trial,
        labels=lab,
        vertices=v["vertices"],
        faces=v["faces"],
        hull=H,
        ranks=rank,
        barycentric=weights,
        positive=pos,
        reflex=reflex,
        folds=len(v["folds"]),
        K={i: enc(interval) for i, interval in K.items()},
        energy=enc(E),
        positiveSum=enc(total),
        topShare=ratio(top),
        hullShare=ratio(extreme),
        volume=v["volume"],
    )


def main():
    results = [measure(*data) for data in source()]
    assert len(results) == 45

    def mid(x):
        return float(sum(map(Q, x)) / 2)

    for k in names:
        rows = [t for t in results if t["type"] == k and t["trial"]]
        (ref,) = [t for t in results if t["type"] == k and not t["trial"]]
        print(k, len(rows), "reference E", mid(ref["energy"]))
        print(
            Counter(
                (
                    tuple(Counter(t["ranks"].values())[i] for i in range(4)),
                    tuple(sorted(t["labels"][i] for i in t["positive"])),
                    len(t["reflex"]),
                    t["folds"],
                )
                for t in rows + [ref]
            )
        )
        for metric in ("positiveSum", "energy"):
            L = sorted(rows, key=lambda t: mid(t[metric]))
            print(
                metric,
                [
                    (
                        t["trial"],
                        mid(t[metric]),
                        mid(t[metric]) / math.pi ** (2 if metric == "energy" else 1),
                    )
                    for t in (L[0], L[len(L) // 2], L[-1])
                ],
            )
    (d / "measures.json").write_text(
        json.dumps(results, sort_keys=True, indent=1) + "\n",
        encoding="utf8",
        newline="\n",
    )
    with (d / "sample.csv").open("w", encoding="utf8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(
            [
                "type",
                "trial",
                "extreme",
                "edge",
                "facet",
                "interior",
                "positive",
                "negative",
                "hull_vertices",
                "positive_vertices",
                "top4_share",
                "hull_share",
                "sum_positive_rad",
                "energy_rad2",
                "energy_over_pi2",
                "volume",
            ]
        )
        for t in results:
            counts = Counter(t["ranks"].values())
            out.writerow(
                [
                    t["type"],
                    t["trial"] or "reference",
                    *(counts[i] for i in (3, 2, 1, 0)),
                    len(t["positive"]),
                    24 - len(t["positive"]),
                    " ".join(t["hull"]),
                    " ".join(t["positive"]),
                    mid(t["topShare"]),
                    mid(t["hullShare"]),
                    mid(t["positiveSum"]),
                    mid(t["energy"]),
                    mid(t["energy"]) / math.pi**2,
                    t["volume"],
                ]
            )


if __name__ == "__main__":
    main()
