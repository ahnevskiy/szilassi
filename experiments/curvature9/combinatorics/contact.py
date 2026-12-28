"""Check the combinatorial end of the contact argument independently of SAT."""

from collections import Counter

from formula import TYPES, blocked, data

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
expected = {
    "mizhaev": [{(5, 8), (20, 24)}],
    "rost-vigh": [{(1, 2), (3, 4)}, {(13, 16), (14, 15)}],
}
for key in TYPES:
    faces, tri, _ = data(key)
    _, rows, _ = blocked(key)
    assert len(rows) == len(expected[key])
    for row, goal in zip(rows, expected[key]):
        positive = set(row["positive"])
        incidence = [len(set(face) & positive) for face in faces]
        assert sorted(incidence) == [1] * 4 + [2] * 4
        pairs = [
            tuple(sorted(set(face) & positive))
            for face in faces
            if len(set(face) & positive) == 2
        ]
        assert Counter(pairs) == Counter({pair: 2 for pair in goal})
        adjacent = {
            tuple(sorted((v, w)))
            for face in faces
            for v, w in zip(face, face[1:] + face[:1])
            if {v, w} <= positive
        }
        assert adjacent == goal and len(set().union(*adjacent)) == 4
        reflex = [v for one_face in row["reflex"] for v in one_face]
        assert sorted(reflex) == sorted(set(tri) - positive)
        foreign = [
            len(set(face) - (positive | set(row["reflex"][i])))
            for i, face in enumerate(faces)
        ]
        assert min(foreign) >= 4
        print(
            key,
            sorted(positive),
            "two disjoint contact edges",
            sorted(adjacent),
            "hull labels per face",
            incidence,
        )
