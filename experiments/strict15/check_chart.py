"""Verify the finite implication paths in a chart certificate directly.

Coordinates of every triple are obtained by solving its linear system
over the rationals. Arc membership is checked by a scalar comparison, with
no access to the implication graph or sign predicates of chart.py.
"""
from fractions import Fraction
from itertools import combinations, product

from experiments.strict15 import audit


def solve(rows):
    a = [list(map(Fraction, r)) for r in rows]
    for col in range(3):
        pivot = next((i for i in range(col, 3) if a[i][col]), None)
        audit.require(pivot is not None, "parallel normals")
        a[col], a[pivot] = a[pivot], a[col]
        a[col] = [v / a[col][col] for v in a[col]]
        for k in range(3):
            if k != col:
                a[k] = [s-a[k][col]*t for s, t in zip(a[k], a[col])]
    return tuple(r[3] for r in a)


def radius(rows):
    """Recompute the max-entry radius by Gauss-Jordan on normalized rows."""
    m = [[Fraction(x, max(map(abs, row))) for x in row] +
         [Fraction(k == j) for j in range(4)] for k, row in enumerate(rows)]
    for k in range(4):
        i = next(i for i in range(k, 4) if m[i][k])
        m[k], m[i] = m[i], m[k]
        m[k] = [x/m[k][k] for x in m[k]]
        for i in range(4):
            if i != k:
                m[i] = [x-m[i][k]*v for x, v in zip(m[i], m[k])]
    return 1/max(sum(abs(sum(x*s for x, s in zip(r[4:], signs))) for r in m)
                 for signs in product([-1, 1], repeat=4))


def verify(record, proof):
    n = len(record["planes"])
    audit.require((n == 15 and type(record["scheme"]) is int and 1 <= record["scheme"] <= 16)
                  or (n, record["scheme"]) in ((4, "tetrahedron"), (7, "szilassi")),
                  "scheme and plane count disagree")
    audit.require(all(len(row) == 4 and all(type(x) is int for x in row)
                      for row in record["planes"]), "not integer plane equations")
    chains = proof["chains"] if isinstance(proof, dict) else proof
    for chain in chains:
        audit.require(len(chain) >= 2, "short chain")
        for lit in chain:
            audit.require(len(lit) == 3 and all(type(x) is int for x in lit) and
                          0 <= lit[0] < lit[1] < n and lit[2] in (0, 1), "invalid literal")
    word = (list(audit.inputs()["maps"])[record["scheme"]-1] if n == 15
            else audit.model_words(record["scheme"])[1])
    triples = [tuple(int(c, 16) for c in v) for v in word.split()]
    xyz = {t: solve([record["planes"][i] for i in t])
           for t in combinations(range(n), 3)}
    audit.require(len(set(xyz.values())) == len(xyz), "four concurrent planes")
    ends = {e: [xyz[t] for t in triples if set(e) <= set(t)]
            for e in combinations(range(n), 2)}

    def contains(lit, t):
        i, j, bit = lit
        audit.require(i < j and bit in (0, 1), "malformed literal")
        a, b = ends[i, j]
        k = next(c for c in range(3) if a[c] != b[c])
        x = xyz[t][k]
        audit.require(x not in (a[k], b[k]), "incident point")
        return (min(a[k], b[k]) < x < max(a[k], b[k])) != bool(bit)

    if isinstance(proof, dict):
        i = proof["face"]
        chains = proof["chains"]
        audit.require(type(i) is int and 0 <= i < n and len(chains) == n-1, "invalid face")
        audit.require({tuple(s[-1][:2]) for s in chains} ==
                      {e for e in ends if i in e}, "incomplete face")
        audit.require(sum(s[-1][2] for s in chains) % 2 == 1, "even parity")
    else:
        chains = proof
        audit.require(len(chains) == 2 and list(chains[0][0]) == list(chains[1][-1]),
                      "need two opposite implications")
    required = set()
    for chain in chains:
        i, j, bit = chain[0]
        audit.require(list(chain[-1]) == [i, j, 1-bit], "bad endpoints")
        for a, b in zip(chain, chain[1:]):
            t = tuple(sorted(set(a[:2]) | set(b[:2])))
            audit.require(len(t) == 3 and t not in triples, "not an unused triple")
            audit.require(contains(a, t) and not contains(b, t), "wrong implication")
            for lit in (a, b):
                for v in triples:
                    if set(lit[:2]) <= set(v):
                        required.add(tuple(sorted(set(v) | set(t))))
    if "radius" in record or "support" in record:
        audit.require(record["support"] == [list(q) for q in sorted(required)], "wrong support")
        r = min(radius([record["planes"][k] for k in q]) for q in required)
        audit.require(0 < r == Fraction(record["radius"]), "wrong box radius")
    return sum(len(x)-1 for x in chains)
