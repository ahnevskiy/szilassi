"""09.6. Rational symmetric witnesses, no optimization needed for verification."""

import json

from measure import MODELS, PI_HI, PI_LO, Q, d, enc, intersect, load, measure, verify


def example(key, n):
    if key == "rost-vigh":
        a = Q("2.193168105195625")
        b, c, e, h = Q(n), Q("0.549554512013013"), 3 * Q(n, 4), Q(6, 25)
        return [
            [a, -b, -1, 1],
            [-a, b, -1, 1],
            [a, b, 1, 1],
            [-a, -b, 1, 1],
            [c, -e, 1, -h],
            [-c, e, 1, -h],
            [c, e, -1, -h],
            [-c, -e, -1, -h],
        ]
    a, b, c, h = Q("19.89"), Q("0.0223"), Q("20.082"), Q("0.98576")
    return [
        [a, b, -1, -h],
        [-a, -b, -1, -h],
        [c, 0, 1, 1],
        [-c, 0, 1, 1],
        [0, c, -1, 1],
        [0, -c, -1, 1],
        [b, -a, 1, -h],
        [-b, a, 1, -h],
    ]


def certify(key, P):
    base = load(MODELS / (key + ".json"))
    labels = {v: v for v in base["vertices"]}
    tri = {
        v: [f for f, cycle in enumerate(base["faces"].values()) if v in cycle]
        for v in labels
    }
    pts = {v: list(map(str, intersect(P, t))) for v, t in tri.items()}
    v = verify(dict(vertices=pts, faces=base["faces"]), mode="broad")
    out = measure(key, None, v, labels)
    assert out["hull"] == out["positive"] and len(out["positive"]) == 4
    a, b = map(Q, out["energy"])
    lo, hi = a / (4 * PI_HI**2), b / (4 * PI_LO**2)
    assert (
        (Q(38, 7) < lo <= hi < Q(38, 7) + Q(1, 10**10))
        if key == "rost-vigh"
        else (Q(65, 12) < lo <= hi < Q("5.743"))
    )
    print(key, float(lo), float(hi), float(b))
    return dict(
        model=key,
        planes=[list(map(str, p)) for p in P],
        normalized=enc((lo, hi)),
        result=out,
    )


if __name__ == "__main__":
    zs = [certify(k, example(k, 10**6)) for k in ("mizhaev", "rost-vigh")]
    (d / "symmetric.json").write_text(
        json.dumps(zs, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n"
    )
