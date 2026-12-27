"""Rational checks for docs/18-curvature-angles.md.

Run python -B -m experiments.evolution.check_angles from the repository root.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product

from experiments.evolution.check_limits import (
    HULL,
    REG,
    base,
    cross,
    det,
    dot,
    faces,
    metric_check,
    pairs,
    params,
    realize,
    replace,
    sub,
    validate,
)

if not __debug__:
    raise RuntimeError("Run without -O so all certificates are evaluated.")

# A label Vf denotes the interior angle of face f at vertex V. Constants
# for co-oriented rays 0 and 2 distinguish convex from reflex corners.
LABEL = dict(
    zip(
        "ABCDPQRSTUEGXY",
        [
            "124",
            "145",
            "235",
            "256",
            "012",
            "045",
            "023",
            "056",
            "016",
            "034",
            "246",
            "135",
            "136",
            "346",
        ],
    )
)
NAME = {v: k for k, v in LABEL.items()}
REFLEX = frozenset(["R2", "E2", "S5", "G5", "X3", "Y6", "T1", "U4"])
# Rows of the table in docs/18-curvature-angles.md, grouped by the event producing the angle.
# Each value lists, in order, angles tending to 0, pi, 2pi.
EVENTS = {
    "A": ("X1 C2 D2 Y4", "G1 Q4", "T1 R2 U4"),
    "B": ("X1 C5 D5 Y4", "P1 E4", "T1 S5 U4"),
    "C": ("A2 B5 Q5 Y3", "P2 E2 U3", "S5 X3"),
    "D": ("A2 B5 P2 X6", "G5 Q5 T6", "R2 Y6"),
    "R": ("", "R0 R3", "R2"),
    "S": ("", "S0 S6", "S5"),
    "T": ("", "T0 T6", "T1"),
    "U": ("", "U0 U3", "U4"),
}
ZERO, ONE = Q(0), Q(1)


def corners():
    for face, cycle in faces.items():
        for i, center in enumerate(cycle):
            yield NAME[center] + face, cycle[i - 1], center, cycle[(i + 1) % len(cycle)]


def check_turns(pts):
    areas = {
        f: tuple(map(sum, zip(*(cross(pts[a], pts[b]) for a, b in pairs(cycle)))))
        for f, cycle in faces.items()
    }
    for key, a, b, c in corners():
        turn = dot(areas[key[1]], cross(sub(pts[b], pts[a]), sub(pts[c], pts[b])))
        assert turn and (turn < 0) == (key in REFLEX), key


def angles(pts, skip=None):
    out = {}
    for key, a, b, c in corners():
        if skip in (a, b, c):
            continue
        x, y = sub(pts[a], pts[b]), sub(pts[c], pts[b])
        if not any(cross(x, y)):
            d = dot(x, y)
            assert d, (key, "zero edge")
            out[key] = 1 if d < 0 else (2 if key in REFLEX else 0)
    return out


def expected(events):
    out = {}
    for event in events:
        for index, keys in enumerate(EVENTS[event]):
            for key in keys.split():
                assert out.setdefault(key, index) == index
    return out


def check_projection():
    pts = realize(REG)
    check_turns(pts)
    assert not angles(pts)
    table = {
        "A1": ("BGXTP", "4/5 15/16 3/8"),
        "B4": ("AEYUQ", "4/5 15/16 3/8"),
        "A2": ("PRCDE", "1/2 -1/2 3/2"),
        "B5": ("QSDCG", "1/2 -1/2 3/2"),
        "A4": ("EYUQB", "11/26 1/4 2/3"),
        "B1": ("GXTPA", "11/26 1/4 2/3"),
        "C2": ("DEAPR", "5/16 5/4 10/9"),
        "D5": ("CGBQS", "5/16 5/4 10/9"),
        "C3": ("RUYXG", "8/33 88/93 8/63"),
        "D6": ("STXYE", "8/33 88/93 8/63"),
        "C5": ("GBQSD", "-1 -5/11 -3/5"),
        "D2": ("EAPRC", "-1 -5/11 -3/5"),
    }
    for i, label in enumerate(HULL):
        shadows = {}
        for v, raw in base["vertices"].items():
            if v == label:
                continue
            x, y, z = map(Q, raw)
            row = [
                (z + 6) / 18 + y / 9,
                (z + 6) / 18 - y / 9,
                (3 - z) / 18 + x / 12,
                (3 - z) / 18 - x / 12,
            ]
            row[i] = ZERO
            shadows[v] = tuple(x / sum(row) for j, x in enumerate(row) if i != j)
        assert angles(shadows, label) == expected(NAME[label]), label
        for face in label:
            cycle = faces[face]
            j = cycle.index(label)
            strip = cycle[j + 1 :] + cycle[:j]
            names, values = table[NAME[label] + face]
            assert "".join(NAME[v] for v in strip) == names
            start = shadows[strip[0]]
            axis = sub(shadows[strip[-1]], start)
            for v, val in zip(strip[1:-1], values.split()):
                assert sub(shadows[v], start) == tuple(Q(val) * x for x in axis)


def check_minors(w):
    alpha, beta, t = w[:3]
    _, _, _, _, _, L, J, I, M = params(w)
    forms = [
        (1, 1, t - 1, -t),
        (0, 0, -alpha, 1),
        (0, 1, 0, 0),
        (-L, -M, 0, 1),
        (0, 0, 1, -beta),
        (1, 0, 0, 0),
        (-I, -J, 1, 0),
    ]
    table = {
        "A": (0, 1 - alpha * beta),
        "B": (1, 1 - alpha * beta),
        "C": (2, 1),
        "D": (3, 1),
        "P": (2, 1),
        "Q": (3, 1),
        "R": (3, L * (1 - t)),
        "S": (2, J * t),
        "T": (2, I - J),
        "U": (3, M - L),
        "E": (0, beta),
        "G": (1, alpha),
        "X": (2, M * I - L * J),
        "Y": (3, M * I - L * J),
    }
    for name, (omitted, value) in table.items():

        def minor(j, name=name):
            return abs(
                det(
                    *(
                        tuple(x for k, x in enumerate(forms[int(face)]) if k != j)
                        for face in LABEL[name]
                    )
                )
            )

        assert minor(omitted) == value, (name, minor(omitted), value)
        assert bool(value) == any(minor(j) for j in range(4)), name


def families():
    for apex, event, low_i, low_m in product("-ABCD", "-SR", (False, True), (False, True)):
        if (apex, event) in (("C", "R"), ("D", "S")):
            continue
        flags = apex.strip("-") + event.strip("-")
        if event == "R" and low_i:
            flags += "T"
        if event == "S" and low_m:
            flags += "U"
        yield flags, low_i, low_m


def path(flags, low_i, low_m, tau):
    alpha0 = ONE if "C" in flags else Q(1, 2)
    beta0 = ONE if "D" in flags else Q(1, 2)
    w = replace(
        REG,
        alpha=ONE - tau if "C" in flags else alpha0,
        beta=ONE - tau if "D" in flags else beta0,
        lam=tau if "A" in flags else 2,
        mu=tau if "B" in flags else 2,
        t=1 - tau**2 if "R" in flags else tau**2 if "S" in flags else Q(1, 2),
        bI=tau if low_i else 2,
        bM=tau if low_m else 2,
    )
    if "U" in flags:
        w = replace(w, p=ONE - tau, bM=tau * (1 - alpha0 * beta0) / beta0**2)
    if "T" in flags:
        w = replace(w, h=tau, bI=tau * (1 - alpha0 * beta0) / alpha0**2)
    return w


def audit():
    check_projection()
    profiles = set()
    never = {k for k, *_ in corners()}
    assert len(never) == 42
    count = 0
    mins = [ONE] * 3
    for flags, low_i, low_m in families():
        args = flags, low_i, low_m
        count += 1
        w = path(*args, ZERO)
        check_minors(w)
        pts = realize(w)
        ratios = metric_check(pts)
        mins = [min(x, y) for x, y in zip(mins, ratios)]
        actual = angles(pts)
        assert actual == expected(flags), (args, actual, expected(flags))
        profiles.add(tuple(sorted(actual.items())))
        never.difference_update(actual)
        for tau in (Q(1, 1000), Q(1, 100000)):
            w1 = path(*args, tau)
            check_minors(w1)
            validate(w1)
            p1 = realize(w1)
            check_turns(p1)
            metric_check(p1)
            assert not angles(p1)
            err = max(abs(x - y) for v in pts for x, y in zip(pts[v], p1[v]))
            assert err < 20 * tau, (args, err, tau)
    counts = Counter(map(len, profiles))
    assert count == 52 and len(profiles) == 21
    assert counts == {0: 1, 3: 2, 6: 2, 9: 4, 11: 4, 12: 2, 13: 4, 14: 2}
    assert never == {"P0", "Q0", "A1", "B1", "G3", "C3", "B4", "A4", "E6", "D6"}
    assert mins == [Q(1, 1089), Q(6889, 8167500), Q(1, 1800)]
    return count, profiles, counts, never, mins


def main():
    count, profiles, counts, never, mins = audit()
    print("Limits with strict metric slack:", count)
    print("Strict rational approaches checked:", 2 * count)
    print("Distinct labelled angle profiles:", len(profiles))
    print("Histogram by number of degenerate angles:", dict(sorted(counts.items())))
    print("Angles that never degenerate:", *sorted(never))
    print("Worst squared ratios l^2, area^2, volume^2 at the limits:", *mins)


if __name__ == "__main__":
    main()
