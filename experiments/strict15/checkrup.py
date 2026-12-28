"""Check a textual DRUP refutation without importing the solver or CNF encoder.

Usage: python -ISB experiments/strict15/checkrup.py formula.cnf proof.drup

Read one zero-terminated clause per line. Keep all clauses, even those marked
for deletion. Each addition C must cause a propagation conflict under not C
in the input plus earlier verified additions. Keeping clauses can only help
this test and all retained clauses are consequences of the input. Require an
explicit verified empty clause. General RAT steps are not supported.
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path


class Propagator:
    """Positions 0 and 1 of every long clause are its two watched literals."""

    def __init__(self, variables):
        size = 2 * variables + 1
        # A negative index addresses the other half of the same array.
        self.value = [0] * size
        self.binary = [[] for _ in range(size)]
        self.watches = [[] for _ in range(size)]
        self.trail = []
        self.conflict = False

    def add(self, clause):
        """Insert a premise or a verified lemma at the permanent level."""
        if self.conflict or any(self.value[x] > 0 for x in clause):
            return
        c = [x for x in clause if not self.value[x]]
        if len(c) == 0:
            self.conflict = True
        elif len(c) == 1:
            x = c[0]
            self.value[x], self.value[-x] = 1, -1
            self.trail.append(x)
        elif len(c) == 2:
            self.binary[-c[0]].append(c[1])
            self.binary[-c[1]].append(c[0])
        else:
            self.watches[c[0]].append(c)
            self.watches[c[1]].append(c)

    def propagate(self, head):
        """Return True only on a conflict. Moving watches survives rollback."""
        val, trail = self.value, self.trail
        binary, watches = self.binary, self.watches
        while head < len(trail):
            lit = trail[head]
            head += 1
            for other in binary[lit]:
                if val[other] < 0:
                    return True
                if not val[other]:
                    val[other], val[-other] = 1, -1
                    trail.append(other)
            false = -lit
            rows = watches[false]
            i = 0
            while i < len(rows):
                c = rows[i]
                if c[0] == false:
                    c[0], c[1] = c[1], c[0]
                other = c[0]
                if val[other] > 0:
                    i += 1
                    continue
                for k in range(2, len(c)):
                    if val[c[k]] >= 0:
                        c[1], c[k] = c[k], false
                        watches[c[1]].append(c)
                        rows[i] = rows[-1]
                        rows.pop()
                        break
                else:
                    if val[other] < 0:
                        return True
                    val[other], val[-other] = 1, -1
                    trail.append(other)
                    i += 1
        return False

    def rup(self, clause):
        if self.conflict:
            return True
        val, trail = self.value, self.trail
        level = len(trail)
        try:
            for x in clause:
                # Contradict a known literal, or both signs of one variable.
                if val[x] > 0:
                    return True
                if not val[x]:
                    val[-x], val[x] = 1, -1
                    trail.append(-x)
            return self.propagate(level)
        finally:
            while len(trail) > level:
                x = trail.pop()
                val[x] = val[-x] = 0


def lines(path, digest):
    with path.open("rb") as file:
        for i, raw in enumerate(file, 1):
            digest.update(raw)
            words = raw.split()
            if words and words[0] != b"c":
                yield i, words


LITERAL = re.compile(rb"-?[1-9][0-9]*")


def parse(words, n, location):
    if not words or words[-1] != b"0":
        raise ValueError(f"{location}: expected terminating zero")
    row = []
    for token in words[:-1]:
        if not LITERAL.fullmatch(token) or abs(x := int(token)) > n:
            raise ValueError(f"{location}: invalid literal {token!r}")
        row.append(x)
    return list(dict.fromkeys(row))


def check(cnf, proof):
    cnf_digest, proof_digest = hashlib.sha256(), hashlib.sha256()
    stream = lines(Path(cnf), cnf_digest)
    _, header = next(stream, (None, []))
    if (len(header) != 4 or header[:2] != [b"p", b"cnf"]
            or not all(token.isdigit() for token in header[2:])):
        raise ValueError("invalid DIMACS header")
    n, expected = map(int, header[2:])
    engine = Propagator(n)
    count = 0
    for i, words in stream:
        engine.add(parse(words, n, f"CNF line {i}"))
        count += 1
    if count != expected:
        raise ValueError(f"DIMACS expected {expected} clauses, got {count}")
    engine.conflict = engine.conflict or engine.propagate(0)
    additions = deletions = 0
    finished = False
    for i, words in lines(Path(proof), proof_digest):
        delete = words[0] == b"d"
        row = parse(words[1:] if delete else words, n, f"proof line {i}")
        if delete:
            deletions += 1
            continue
        if finished:
            raise ValueError(f"proof line {i}: addition after empty clause")
        if not engine.rup(row):
            raise ValueError(f"proof line {i}: addition is not RUP")
        additions += 1
        finished = not row
        head = len(engine.trail)
        engine.add(row)
        if not engine.conflict and len(engine.trail) > head:
            engine.conflict = engine.propagate(head)
    if not finished:
        raise ValueError("proof is missing the empty clause")
    return dict(verified="UNSAT", variables=n, clauses=count, additions=additions,
                deletions_ignored=deletions, cnf_sha256=cnf_digest.hexdigest(),
                proof_sha256=proof_digest.hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cnf", type=Path)
    parser.add_argument("proof", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.cnf, args.proof), sort_keys=True))
    except (ValueError, OSError) as exc:
        sys.exit(f"NOT VERIFIED: {exc}")
