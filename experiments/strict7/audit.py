"""Small scalar certificate reader. Does not use verify.py or its bit tables."""

import json
from itertools import combinations
from pathlib import Path


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def names(sequence, length):
    return ["".join(s) for s in combinations(sequence, length)]


def sign_map(keys, signs):
    check(len(keys) == len(signs) and set(signs) <= set("+-"), "sign alphabet")
    return dict(zip(keys, (1 if s == "+" else -1 for s in signs)))


def ordered(table, name):
    """Sort a bracket with explicit adjacent transpositions."""
    value = 1
    chars = list(name)
    for i in range(len(chars)):
        for j in range(len(chars)-1, i, -1):
            if chars[j] < chars[j-1]:
                chars[j-1], chars[j] = chars[j], chars[j-1]
                value *= -1
    return value * table["".join(chars)]


def read_case(data, case):
    B = sign_map(data["bracket_order"], case["brackets"])
    D = sign_map(data["normal_order"], case["normals"])
    check(all(B[q] == 1 for q in data["fixed_positive"]) and D["012"] == 1,
          "gauge")

    def side(v, f):
        return 0 if f in v else ordered(B, v+f)*D[v]

    for pair in names("0123456", 2):
        others = [x for x in "0123456" if x not in pair]
        for a, b, c, d in combinations(others, 4):
            def minor(x, y):
                return ordered(B, pair+x+y)
            values = [minor(a, b)*minor(c, d), -minor(a, c)*minor(b, d),
                      minor(a, d)*minor(b, c)]
            check(min(values) < 0 < max(values), "Grassmann-Pluecker")

    reflex = []
    for f, loop in data["face_cycles"].items():
        edges = list(zip(loop[-1:] + loop[:-1], loop))
        lines = []
        for a, b in edges:
            plane, = set(a).intersection(b) - {f}
            lines.append(plane)
        check(len(set(lines)) == 6, "repeated neighboring face")
        for i, j in combinations(range(6), 2):
            a, b = edges[i]
            c, d = edges[j]
            if set(edges[i]).isdisjoint(edges[j]):
                check(side(a, lines[j])*side(b, lines[j]) == 1 or
                      side(c, lines[i])*side(d, lines[i]) == 1, "crossing")
        corners = case["reflex_by_face"][f]
        check(len(corners) < 3 and set(corners) <= set(loop), "minority")
        reflex.extend(corners)
        for i, (a, b) in enumerate(edges):
            prev, nxt = loop[i-2], loop[(i+1) % 6]
            same_turn = (a in corners) == (b in corners)
            check(same_turn == (side(prev, lines[i]) == side(nxt, lines[i])),
                  "turn at consecutive corners")
    check(len(reflex) == len(set(reflex)) == 8, "eight distinct saddles")
    plus = set(D) - set(reflex)
    check(case["positive"] == sorted(plus), "positive labels")
    check(len(case["nonextreme"]) == 2, "two eliminations")
    for record in case["nonextreme"]:
        v, w = record["v"], record["w"]
        check(v in plus and w in D and v != w, "witness vertices")
        plus.remove(v)
        adj = sorted(u for u in D if len(set(u) & set(v)) == 2)
        check(adj == record["neighbors"], "edge basis")
        coeff = []
        for u in adj:
            face, = set(v) - set(u)
            coeff.append(side(w, face) * side(u, face))
        check(max(coeff) <= 0 and min(coeff) < 0 and
              coeff == record["coefficient_signs"], "wrong opposite octant")
    check(case["extreme_candidates"] == sorted(plus), "four survivors")


def audit(data):
    faces = "0123456"
    check(data["format"] == "strict7-1", "format")
    check(data["bracket_order"] == names(faces, 4), "brackets")
    check(data["fixed_positive"] == names("01234", 4)+["0125", "0126"], "gauge")
    vertices = data["normal_order"]
    check(vertices == sorted(set(vertices)) and len(vertices) == 14 and
          set(vertices) <= set(names(faces, 3)), "vertices")
    for pair in names(faces, 2):
        check(sum(set(pair) <= set(v) for v in vertices) == 2, "two endpoints")
    check(sorted(data["face_cycles"]) == list(faces), "faces")
    for f, loop in data["face_cycles"].items():
        check(sorted(loop) == [v for v in vertices if f in v], "face cycle")
    cases = data["cases"]
    check(len(cases) == len({(c["brackets"], c["normals"]) for c in cases}) == 21,
          "21 distinct cases")
    for case in cases:
        read_case(data, case)


if __name__ == "__main__":
    path = Path(__file__).with_name("certificates.json")
    audit(json.loads(path.read_text(encoding="utf-8")))
    print("Scalar checks passed for all 21 cases and 42 witnesses.")
