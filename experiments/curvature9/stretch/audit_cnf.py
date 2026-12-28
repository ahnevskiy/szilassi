"""Independent reconstruction and audit of the two blocked CNFs and RUP proofs.

No SAT library. Read the original repository controls, not the combinatorics
module's copies. Reconstruct the sign constraints by full truth tables. Enumerate
all combinatorial automorphisms, and hence all relabeled control assignments.
Compare clauses including multiplicities. Check proof via bit-parallel counting.
"""

import json
import sys
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations as choose
from itertools import permutations, product
from pathlib import Path

from experiments.surfaces.verify import MODELS, det, dot, load, verify

if not __debug__:
    raise RuntimeError("Run without -O")

HOME = Path(__file__).resolve().parent
COMBO = HOME.parent / "combinatorics"


def canonical(clauses):
    return sorted(tuple(sorted(c)) for c in clauses)


def sign(x):
    assert x
    return 1 if x > 0 else -1


def hash_file(path):
    return sha256(path.read_bytes()).hexdigest()


def generate(key):
    model = load(MODELS / (key + ".json"))
    report = verify(model)
    names = list(model["faces"])
    cyc = [tuple(map(int, row)) for row in model["faces"].values()]
    V = range(1, 25)
    F = range(8)
    T = {
        int(v): tuple(sorted(names.index(g) for g in row))
        for v, row in report["incidence"].items()
    }
    assert len(set(T.values())) == 24
    edge_faces = {}
    for i, face in enumerate(cyc):
        for u, v in zip(face[-1:] + face[:-1], face):
            edge_faces.setdefault(frozenset((u, v)), set()).add(i)
    assert all(len(adj) == 2 for adj in edge_faces.values())

    def other(i, a, b):
        (g,) = edge_faces[frozenset((a, b))] - {i}
        return g

    # Variable numbers are the external certificate format.
    br = {q: n for n, q in enumerate(choose(range(9), 4), 1)}
    sd, cv = {}, {}
    for v in V:
        for i in F:
            if i in T[v]:
                cv[v, i] = 247 + len(cv)
            else:
                sd[v, i] = 127 + len(sd)
    cnf = []

    def rule(lits, legal):
        """Forbid each Boolean row violating the given predicate."""
        assert len({abs(l) for l in lits}) == len(lits)
        for row in product((False, True), repeat=len(lits)):
            if not legal(*row):
                cnf.append([l if not x else -l for l, x in zip(lits, row)])

    # Orient each plane so the smallest indexed vertex outside it is positive.
    first = {i: min(v for v in V if i not in T[v]) for i in F}
    for i in F:
        cnf.append([sd[first[i], i]])
    cnf.append([br[T[1] + (8,)]])
    # Inserting f into the sorted triple incurs one sign change per row passed.
    for (v, i), y in sd.items():
        q = tuple(sorted(T[v] + (i,)))
        odd = q.index(i) % 2 == 0
        rule((y, br[q], br[T[v] + (8,)]), lambda a, b, c: a == ((b == c) != odd))
    # Two reflex corners would overlap on the opposite ray.
    for v in V:
        for f, g in choose(T[v], 2):
            rule((cv[v, f], cv[v, g]), lambda x, y: x or y)
    for i, face in enumerate(cyc):
        edges = []
        for j in range(len(face)):
            a, u, v, b = (face[(j + k) % len(face)] for k in (-1, 0, 1, 2))
            g = other(i, u, v)
            edges.append(((u, v), g))
            # Neighbors on same side iff the two turns agree.
            rule(
                (cv[u, i], cv[v, i], sd[a, g], sd[b, g]),
                lambda A, B, C, D: (A == B) == (C == D),
            )
            # Every further intersection vertex of these two planes is outside uv.
            for w in set(face).intersection(cyc[g]) - {u, v}:
                (h,) = [k for k in T[w] if k != i and k != g]
                rule((sd[u, h], sd[v, h]), lambda x, y: x == y)
        # Disallow a proper crossing, skipping endpoint incidences.
        for ((u, v), g), ((a, b), h) in choose(edges, 2):
            if {u, v}.intersection(cyc[h]) or {a, b}.intersection(cyc[g]):
                continue
            rule(
                (sd[a, g], sd[b, g], sd[u, h], sd[v, h]),
                lambda A, B, C, D: (A == B) or (C == D),
            )
    # In each GP relation the row-sort parity of the two factors together
    # is identical for the three pairings. Work directly with sorted brackets.
    for six in choose(range(9), 6):
        for base in choose(six, 2):
            a, b, c, d = sorted(set(six) - set(base))

            def pair(x, y):
                return br[tuple(sorted((*base, x, y)))]

            rule(
                (
                    pair(a, b),
                    pair(c, d),
                    pair(a, c),
                    pair(b, d),
                    pair(a, d),
                    pair(b, c),
                ),
                lambda p, q, r, s, t, u: not ((p == q) == (r != s) == (t == u)),
            )

    # Find *all* face permutations preserving vertex triples and incidence edges.
    vertex = {t: v for v, t in T.items()}
    perms = []
    for perm in permutations(F):
        pi = {}
        for v in V:
            t = tuple(sorted(perm[f] for f in T[v]))
            if t not in vertex:
                break
            pi[v] = vertex[t]
        else:
            if all(frozenset((pi[u], pi[v])) in edge_faces for u, v in edge_faces):
                perms.append((perm, pi))
    rows = [(a, b, c, -d) for a, b, c, d in (report["planes"][f] for f in names)]
    pts = {int(v): (*map(Q, p), 1) for v, p in model["vertices"].items()}
    reflex = {(int(c["vertex"]), names.index(c["face"])) for c in report["cuts"]}

    def det4(matrix):
        # Laplace expansion down the fourth column.
        return sum(
            (-1) ** (3 - i)
            * r[-1]
            * det(*(q[:3] for j, q in enumerate(matrix) if j != i))
            for i, r in enumerate(matrix)
        )

    target = set()
    for perm, pi in perms:
        # Relabel by pulling a control back along this automorphism.
        planes = []
        for f in F:
            n = rows[perm[f]]
            s = sign(dot(n, pts[pi[first[f]]]))
            planes.append(tuple(s * x for x in n))
        planes.append((0, 0, 0, 1))
        orientation = sign(det4([planes[f] for f in (*T[1], 8)]))
        truth = {}
        for t, x in br.items():
            truth[x] = orientation * sign(det4([planes[i] for i in t]))
        for (v, f), x in sd.items():
            truth[x] = sign(dot(pts[pi[v]], planes[f]))
        for (v, f), x in cv.items():
            truth[x] = -1 if (pi[v], perm[f]) in reflex else 1
        assert set(truth) == set(range(1, 319))
        assert all(any(lit * truth[abs(lit)] > 0 for lit in c) for c in cnf)
        target.add(tuple(-x * truth[x] for x in range(1, 319)))
    cnf.extend(sorted(target))
    return cnf, len(perms), len(target)


def rup(base, path):
    """Bit-sliced counters, one lane per clause, all steps checked in order."""
    proof = []
    for line in path.read_text(encoding="ascii").splitlines():
        c = list(map(int, line.split()))
        assert c.pop() == 0
        assert all(1 <= abs(l) <= 318 for l in c)
        proof.append(c)
    assert proof and proof[-1] == [] and all(proof[:-1])
    clauses = base + proof
    # Each bit of occurring[l] indexes a clause containing l. Each bit of
    # planes[b] stores bit b of the number of unassigned literals in a clause.
    occurring = {x: 0 for x in range(-318, 319)}
    planes = [0] * 9
    for j, c in enumerate(clauses):
        assert len(set(map(abs, c))) == len(c)
        assert len(c) < 2 ** len(planes)
        mask = 1 << j
        for lit in c:
            occurring[lit] |= mask
        for b in range(len(planes)):
            if len(c) & (1 << b):
                planes[b] |= mask
    facts_total = 0
    for idx, clause in enumerate(proof, len(base)):
        active = (1 << idx) - 1
        sizes = planes.copy()
        true = set()
        todo = {-x for x in clause}
        while True:
            if any(-l in true or -l in todo for l in todo):
                break
            true.update(todo)
            facts_total += len(todo)
            for x in todo:
                active &= ~occurring[x]
                borrow = active & occurring[-x]
                bit = 0
                while borrow:
                    sizes[bit] ^= borrow
                    borrow &= sizes[bit]
                    bit += 1
            near = active
            for b in sizes[1:]:
                near &= ~b
            if near & ~sizes[0]:
                break  # active empty clause
            assert near, ("Not reverse unit propagating", idx - len(base) + 1, clause)
            todo = set()
            while near:
                last = near & -near
                row = clauses[last.bit_length() - 1]
                (next_fact,) = (x for x in row if -x not in true)
                assert next_fact not in true
                todo.add(next_fact)
                near ^= last
    return dict(
        rup_steps=len(proof), facts_propagated=facts_total, proof_sha256=hash_file(path)
    )


def main():
    result = {}
    for key in ("mizhaev", "rost-vigh"):
        rebuilt, nperm, nblock = generate(key)
        sys.path.insert(0, str(COMBO))
        import formula

        original, _, _ = formula.blocked(key)
        assert canonical(rebuilt) == canonical(original)
        digest = sha256(
            json.dumps(canonical(rebuilt), separators=(",", ":")).encode()
        ).hexdigest()
        print(
            key,
            "identical canonical clauses",
            len(rebuilt),
            nperm,
            nblock,
            digest,
            flush=True,
        )
        proof = rup(rebuilt, COMBO / (key + ".rup"))
        result[key] = dict(
            cnf_clauses=len(rebuilt),
            automorphisms=nperm,
            blocked_assignments=nblock,
            canonical_sha256=digest,
            **proof,
        )
        print(key, proof, flush=True)
    (HOME / "audit.json").write_bytes((json.dumps(result, indent=2) + "\n").encode())


if __name__ == "__main__":
    main()
