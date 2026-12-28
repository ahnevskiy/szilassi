"""Exact controls for the order-only contact criterion (no K15 coordinates).

Compare determinant signs and ray parity with independent rational polygon
sections. The inputs are two repository fixtures and prescribed displacements
of a single plane coefficient. Even if some faces are non-simple, every pair
of simple faces is tested. For that pair an extra shared boundary point is
rejected explicitly, since the simplicity of a third face is not assumed.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
import unittest

from . import audit, rotations
from ..surfaces import verify as exact


def paired(word):
    """Scan from infinity towards the edge. Never enter both disks.

    Starting outside both polygons, the first boundary enters one. The
    next must leave the same polygon. After a matched pair we start over.
    A singleton at the shared edge is harmless.
    """
    return all(a == b for a,b in zip(word[::2], word[1::2]))


def minor(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1)**i * x * minor([r[:i] + r[i+1:] for r in m[1:]])
               for i, x in enumerate(m[0]) if x)


def trial(name, coeff, stats, examples, check_signs=False):
    """Plane rows are (n, -h). Return None for non-uniform input."""
    n, word, faces = audit.model_words(name)
    labels = tuple(range(n))
    ids = audit.DIGITS[:n]
    @lru_cache(None)
    def det(*key):
        return minor([coeff[i][:len(key)] for i in key])

    if any(not det(*key) for d in (3, 4) for key in combinations(labels, d)):
        stats["nongeneric"] += 1
        return None
    stats["generic"] += 1
    marks = {}
    for i, j in combinations(labels, 2):
        def rank(k):
            # Number of other marks preceding k in the positive direction.
            return sum(det(i,j,k,l)*det(i,j,k)*det(i,j,l) > 0
                       for l in labels if l not in (i,j,k))
        row = {k: rank(k) for k in labels if k not in (i,j)}
        audit.require(sorted(row.values()) == list(range(n-2)), "line order")
        marks[i,j] = marks[j,i] = row
    ends = {}
    for f, g in combinations(labels, 2):
        pair = sorted(set(faces[ids[f]]) & set(faces[ids[g]]))
        ends[f,g] = ends[g,f] = [ids.index(k) for u in pair for k in u
                                 if k not in (ids[f], ids[g])]

    def on(i, j, k):
        a,b = ends[i,j]
        r = marks[i,j]
        return (r[a] < r[k]) != (r[b] < r[k])

    def meet(i, j):
        r = marks[i,j]
        a,b = ends[i,j]
        s = {k for k in r if k not in (a,b) and on(i,k,j)}
        t = {k for k in r if k not in (a,b) and on(j,k,i)}
        if s & t:
            return "extraBoundary", None
        low, high = sorted((r[a], r[b]))
        events = sorted(s | t, key=r.get)
        words = ["".join("A" if k in s else "B" for k in ray) for ray in
                 ([k for k in events if r[k] < low], [k for k in reversed(events) if r[k] > high])]
        is_paired = all(map(paired, words))
        for u,v in ((s,t), (t,s)):
            for k in v:
                audit.require(not on(i,j,k), "simple face crossed its own edge")
                if sum((r[a] < r[k]) != (r[x] < r[k]) for x in u) % 2:
                    audit.require(not is_paired, "pair rule missed a piercing")
                    return "piercing", words
        audit.require(is_paired, "pair rule rejected a proper contact")
        return "proper", words

    # Independent reference uses integer-coordinate segment tests and closed
    # interval intersections, with no determinant-sign ray conditions.
    points = {}
    for v in word.split():
        rows = [coeff[ids.index(x)] for x in v]
        points[v] = [str(Fraction(minor([r[:a]+[-r[3]]+r[a+1:3] for r in rows]),
                                  minor([r[:3] for r in rows]))) for a in range(3)]
    vertices, _ = exact.coordinates(dict(vertices=points, faces=faces))
    valid = {}
    for i in labels:
        f = ids[i]
        try:
            valid[f] = exact.face_plane(f, faces[f], vertices)
        except exact.Invalid as err:
            if "nonadjacent sides" not in str(err):
                raise
        simple = not any(on(i,j,k) and on(i,k,j)
                         for j,k in combinations([q for q in labels if q != i],2)
                         if k not in ends[i,j])
        audit.require(simple == (f in valid), "boundary test mismatch")
        stats["simple" if simple else "crossed"] += 1
    proper = len(valid) == n
    for f,g in combinations(valid, 2):
        i,j = ids.index(f), ids.index(g)
        expected = True
        try:
            edge = sorted(set(faces[f]) & set(faces[g]))
            exact.intersect(f,g,faces,valid,vertices,[edge])
        except exact.Invalid as err:
            if "intersection differs" not in str(err):
                raise
            expected = False
        label, words = meet(i,j)
        stats[label] += 1
        if label != "proper":
            examples.setdefault(label, dict(rows=coeff, pair=[f,g], rays=words))
        elif words and max(map(len, words)) >= 2:
            examples.setdefault("paired", dict(rows=coeff, pair=[f,g], rays=words))
        audit.require((label == "proper") == expected, "contact mismatch")
        proper &= expected

    if check_signs:
        # A nontrivial positive control for the CNF: evaluate every clause
        # on actual determinant signs, without a Boolean search.
        row = dict(audit.reconstruct(n, word), word=word)
        inst = rotations.RotationTest(row, labels).build()
        assignment = {}
        for (key,*arg), v in inst.ids.items():
            if key == "det":
                assignment[v] = det(*arg) < 0
            elif key == "xor":
                assignment[v] = sum(assignment[x] for x in arg) % 2 == 1
            else:
                raise ValueError("unexpected variable")
        audit.require(all(any(assignment[abs(x)] == (x>0) for x in clause)
                          for clause in inst.rows), "control violates a clause")
        stats["signedClauses"] += len(inst.rows)
    return proper


def run():
    data = json.loads((audit.MODELS.parent / "certificates.json").read_bytes())
    totals = {}
    for name in ("tetrahedron", "szilassi"):
        stats, examples = Counter(), {}
        rows = [r[:3] + [-r[3]] for _,r in sorted(data[name]["planes"].items())]
        # Fixed, nonrandom polynomial perturbation of scale 10^-6, then a
        # finite test grid for a single coefficient. No candidate selection.
        base = [[1000000*x + (i+2)**k for k,x in enumerate(r)]
                for i,r in enumerate(rows)]
        audit.require(trial(name, base, stats, examples, True), "bad positive control")
        if name == "szilassi":
            for i in range(len(rows)):
                for j in range(4):
                    for step in (-12, -6, -3, -2, -1, 1, 2, 3, 6, 12):
                        sample = [r[:] for r in base]
                        sample[i][j] += 1000000 * step
                        trial(name, sample, stats, examples)
        totals[name] = dict(counts=dict(stats), base=base, examples=examples)
    return totals


class ContactTest(unittest.TestCase):
    def test_pair_rule(self):
        # A K15 ray has at most 11 marks outside the two endpoints.
        for n in range(12):
            for value in range(1 << n):
                bits = [(value >> k) & 1 for k in range(n)]
                mask = 0
                valid = True
                for bit in bits:
                    mask ^= 1 << bit
                    valid &= mask != 3
                self.assertEqual(paired(bits), valid)

    def test_exact_controls(self):
        results = run()
        self.assertEqual(results["tetrahedron"]["counts"]["proper"], 6)
        c = results["szilassi"]["counts"]
        self.assertEqual(c["signedClauses"], 3885)
        for key in ("proper", "crossed", "piercing", "extraBoundary"):
            self.assertGreater(c[key], 0)


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
