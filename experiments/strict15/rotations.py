"""Order and incidence obstructions. SAT is used for discovery, not trusted.

A variable D(i,j,k) is true for a negative normal determinant; Q is the
corresponding 4-row sign of affine plane coefficients (constant LAST).
Edge endpoints are recovered from oriented face walks. No code from
an external formula builder is used here. See the accompanying argument.
"""
import argparse
import hashlib
import json
from itertools import combinations, product
from pathlib import Path
from functools import lru_cache

if __package__:
    from . import audit
else:
    import audit


class Clauses:
    def __init__(self):
        self.ids = {}
        self.rows = {}

    def add(self, *clause):
        r = tuple(sorted(set(clause), key=lambda x: (abs(x), x)))
        if not any(-a in r for a in r):
            self.rows[r] = None

    def var(self, *key):
        return self.ids.setdefault(key, len(self.ids) + 1)

    def parity(self, values, need):
        """Forbid each input vector with the wrong parity."""
        for vals in product((False, True), repeat=len(values)):
            if (sum(vals) % 2) != need:
                self.add(*(-x if b else x for x, b in zip(values, vals)))

    def xor(self, *values):
        key = tuple(sorted(abs(x) for x in values))
        v = self.var('xor', *key)
        self.parity((*key, v), 0)
        return -v if sum(x < 0 for x in values) % 2 else v

    def write(self, file):
        head = f"p cnf {len(self.ids)} {len(self.rows)}\n"
        data = (head + "".join(" ".join(map(str, r)) + " 0\n" for r in self.rows)).encode()
        file.write_bytes(data)
        return hashlib.sha256(data).hexdigest()


def powers(p):
    rows = [tuple(range(len(p)))]
    for _ in range(5):
        row = tuple(p[i] for i in rows[-1])
        if row == rows[0]:
            return rows
        rows.append(row)
    raise ValueError("not a C5 generator")


class RotationTest(Clauses):
    def __init__(self, record, generator):
        super().__init__()
        self.n = n = record['F']
        self.all = tuple(range(n))
        self.group = powers(generator)
        self.link = {int(i, 16): tuple(int(j, 16) for j in word)
                     for i, word in record['neighbors'].items()}
        self.orbit = [min(p[i] for p in self.group) for i in self.all]
        self.reps = sorted(set(self.orbit))
        self.ends = {}
        for f, row in self.link.items():
            for a, g in enumerate(row):
                self.ends[f, g] = row[a - 1], row[(a+1) % len(row)]
        for (f, g), (a, b) in self.ends.items():
            if self.ends[g, f] != (b, a):
                raise ValueError("edge orientation")
            for p in self.group:
                if self.ends[p[f], p[g]] != (p[a], p[b]):
                    raise ValueError("action does not preserve oriented links")
        self.triples = [tuple(int(c, 16) for c in t) for t in record['word'].split()]
        self.lines = sorted({min(tuple(sorted((p[i], p[j]))) for p in self.group)
                             for i, j in combinations(self.all, 2)})
        # Restrict caches to one formula.
        self.det = lru_cache(None)(self.det)
        self.lt = lru_cache(None)(self.lt)
        self.on = lru_cache(None)(self.on)

    def one_orbit(self, *indices):
        return len({self.orbit[i] for i in indices}) == 1

    def det(self, *indices):
        if len(set(indices)) != len(indices):
            raise ValueError("repeated row")
        if len(indices) == 4 and self.one_orbit(*indices):
            raise ValueError("forced concurrency")
        best = min((tuple(sorted(q)), q) for q in
                   (tuple(p[i] for i in indices) for p in self.group))
        result = self.var('det', *best[0])
        return -result if sum(i > j for i, j in combinations(best[1], 2)) % 2 else result

    def lt(self, i, j, k, l):
        # t_k < t_l along n_i cross n_j, by the affine determinant formula.
        return self.xor(self.det(i,j,k), self.det(i,j,l), self.det(i,j,k,l))

    def on(self, i, j, k):
        a,b = self.ends[i,j]
        return self.xor(self.lt(i,j,k,a), self.lt(i,j,k,b))

    def order_axioms(self):
        # For a given line the other planes from that same orbit can all
        # mark exactly the same point. Do not compare coincident marks.
        for i,j in self.lines:
            rest = [k for k in self.all if k not in (i,j)]
            for k,l,m in combinations(rest, 3):
                if any(self.one_orbit(i,j,u,v) for u,v in combinations((k,l,m), 2)):
                    continue
                x,y,z = self.lt(i,j,k,l), self.lt(i,j,l,m), self.lt(i,j,m,k)
                self.add(x,y,z)
                self.add(-x,-y,-z)
        # Signs of D(i,.,.) in a 2D quotient obey the 3-term Pluecker relation.
        for i in self.reps:
            rest = [k for k in self.all if k != i]
            for a,b,c,d in combinations(rest, 4):
                x = self.xor(self.det(i,a,b), self.det(i,c,d))
                y = -self.xor(self.det(i,a,c), self.det(i,b,d))
                z = self.xor(self.det(i,a,d), self.det(i,b,c))
                self.add(x,y,z)
                self.add(-x,-y,-z)

    def boundary(self):
        # A non-vertex triple cannot meet two of the three open edges.
        for i,j,k in combinations(self.all,3):
            if k in self.ends[i,j]:
                continue
            flags = [self.on(i,j,k), self.on(j,k,i), self.on(k,i,j)]
            for x,y in combinations(flags, 2):
                self.add(-x,-y)

    def rotation(self):
        # Choose the generator acting as a positive 72-degree rotation.
        # Plane rows are (s*cos, s*sin, 1, -h) with s > 0. For a fixed orbit
        # triples have cyclic orientation. A fourth row from a different
        # orbit gives the factor h_A - h_B. Axial points are never vertices.
        if len(self.group) != 5 or len(self.reps) != 3:
            raise ValueError("expected three orbits of length five")
        for a,b,c in self.triples:
            if self.one_orbit(a,b,c):
                self.add()
                return
        for a in self.reps:
            cycle = [p[a] for p in self.group]
            for i,j,k in combinations(cycle, 3):
                self.add(-self.det(i,j,k))
                self.add(-self.on(i,j,k))
                self.add(-self.on(j,k,i))
                self.add(-self.on(k,i,j))
                for b in self.all:
                    if self.orbit[b] != a:
                        v = self.var('height', *sorted((a,self.orbit[b])))
                        self.parity((self.det(i,j,k,b), v), int(a > self.orbit[b]))
        a,b,c = self.reps
        x,y,z = self.var('height',a,b),self.var('height',b,c),-self.var('height',a,c)
        self.add(x,y,z)
        self.add(-x,-y,-z)


    def chords(self):
        # AABB brackets factor into a height difference times the oriented
        # area of two chords. Shifting the phase difference by pi flips
        # the sign. We need not guess the actual phases or radii.
        for a,b in combinations(self.reps, 2):
            for i,j in combinations(range(5), 2):
                for k,l in combinations(range(5), 2):
                    q = self.det(self.group[i][a], self.group[j][a],
                                 self.group[k][b], self.group[l][b])
                    half_turns, r = divmod(k+l-i-j, 5)
                    sign = self.var('chord', a, b, r)
                    self.parity((sign, q), half_turns % 2)

    def build(self, chords=True):
        if len(self.group)>1:
            self.rotation()
            if () in self.rows:
                return self
        self.boundary()
        self.order_axioms()
        if chords and len(self.group) > 1:
            self.chords()
        return self


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('inputs', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--emit-only', action='store_true', help='only build formulas, no solver')
    parser.add_argument('--relaxed', action='store_true', help='omit chord equations')
    parser.add_argument('--cases', type=int, nargs='+', default=list(range(1,17)))
    parser.add_argument('--budget', type=int, default=40000)
    args = parser.parse_args()
    if not args.emit_only:
        from pysat.solvers import Solver
    maps = json.loads((args.inputs / 'audit.json').read_bytes())['maps']
    groups = json.loads((args.inputs / 'transport.json').read_bytes())['groups']
    out = args.output
    out.mkdir(exist_ok=True, parents=True)

    def probe(name, row, p):
        inst = RotationTest(row, p).build(chords=not args.relaxed)
        digest = inst.write(out / (name + '.cnf'))
        if args.emit_only:
            return True
        with Solver(name='g4', bootstrap_with=list(inst.rows), with_proof=True) as sat:
            sat.conf_budget(args.budget)
            value = sat.solve_limited()
            stats = sat.accum_stats()
            if value is False:
                proof = sat.get_proof() or ["0"]
                (out / (name + '.drup')).write_text("\n".join(proof)+"\n", encoding='ascii', newline='\n')
            elif value is True:
                answer = set(sat.get_model())
                if any(-l in answer for l in answer) or not all(
                        any(l in answer for l in r) for r in inst.rows):
                    raise ValueError('bad assignment')
                (out / (name + '.model')).write_text(
                    " ".join(map(str, sorted(answer, key=abs)))+"\n", encoding='ascii', newline='\n')
        record = dict(name=name, digest=digest, variables=len(inst.ids),
                      clauses=len(inst.rows), budget=args.budget,
                      sat=value, stats=stats, generator=p)
        (out / (name + '.json')).write_text(json.dumps(record, sort_keys=True)+"\n",
                                              encoding='ascii', newline='\n')
        print(name, value, len(inst.ids), len(inst.rows), stats['conflicts'], flush=True)
        return value

    for name in ('tetrahedron', 'szilassi'):
        n, word, _ = audit.model_words(name)
        row = dict(audit.reconstruct(n, word), word=word)
        if probe(name, row, list(range(n))) is not True:
            raise ValueError('positive control ' + name)
    for i in args.cases:
        row, group = maps[i-1], groups[i-1]
        if row["id"] != i or group["scheme"] != i:
            raise ValueError('index mismatch')
        for idx, p in enumerate(group['automorphisms'][1:],1):
            probe(f'{i:02}-{idx}', row, p)


if __name__ == '__main__':
    main()
