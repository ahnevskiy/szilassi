"""Independent check of two fixed projective frames and finite perturbations."""

import json
from fractions import Fraction as Q
from itertools import combinations

from stretch import (
    HOME,
    MODELS,
    PARAMS,
    THRESHOLDS,
    cross,
    det,
    dot,
    geometry,
    load,
    verify,
)


def minor(rows):
    # Expand down the last column of [n, -d].
    return sum(
        (-1) ** i * q[3] * det(*(r[:3] for j, r in enumerate(rows) if j != i))
        for i, q in enumerate(rows)
    )


def sample(name):
    model = load(MODELS / (name + ".json"))
    rows = verify(model)["planes"]
    frame = list(rows)[:5]
    minors = [minor([rows[f] for f in faces]) for faces in combinations(frame, 4)]
    assert all(minors) and len(minors) == 5
    hull, scales, _, _ = PARAMS[name]
    result = []
    moving = list(rows)[-1]
    for delta in (Q(-1, 100000), Q(0), Q(1, 100000)):
        pts = {}
        for v in model["vertices"]:
            triple = [f for f, cycle in model["faces"].items() if v in cycle]
            a, b, c = [rows[f][:3] for f in triple]
            rhs = [rows[f][3] + (delta if f == moving else 0) for f in triple]
            p = tuple(
                Q(dot(coeff, rhs), det(a, b, c))
                for coeff in zip(cross(b, c), cross(c, a), cross(a, b))
            )
            if not delta:
                assert p == tuple(map(Q, model["vertices"][v]))
            pts[v] = tuple(x * s for x, s in zip(p, scales))
        stats = geometry(pts, model["faces"], hull)
        assert all(r > q * q for r, q in zip(stats["size_ratios_squared"], THRESHOLDS))
        result.append(
            dict(
                delta=delta,
                min_weight=stats["min_weight"],
                ratios_squared=stats["size_ratios_squared"],
            )
        )
    return dict(
        first_five=frame, rows=rows, minors=minors, moving=moving, examples=result
    )


if __name__ == "__main__":
    result = {name: sample(name) for name in PARAMS}
    (HOME / "frame.json").write_bytes(
        (json.dumps(result, indent=2, default=str) + "\n").encode()
    )
    print({k: v["minors"] for k, v in result.items()})
