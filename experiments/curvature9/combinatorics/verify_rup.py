"""Replay both RUP refutations with exact arithmetic, standard library only.
Use replay.py to stage the reference models next to both proofs.
"""

import json
import sys
import time
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

from formula import HERE, TYPES, blocked, data

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def check_rup(initial, additions):
    with_literal = defaultdict(list)
    units = set()

    def remember(clause):
        assert len(set(map(abs, clause))) == len(clause) and 0 not in clause
        if len(clause) == 1:
            units.add(clause[0])
        for lit in clause:
            with_literal[lit].append(clause)

    for c in initial:
        remember(c)

    def conflict(clause):
        # If every literal of the candidate clause were false, the previously
        # verified clauses would force a contradiction by unit propagation.
        assumed = units | {-z for z in clause}
        if any(-z in assumed for z in assumed):
            return True
        queue = list(assumed)
        while queue:
            x = queue.pop()
            for row in with_literal[-x]:
                last = 0
                for y in row:
                    if y in assumed:
                        break
                    if -y not in assumed:
                        if last:
                            break
                        last = y
                else:
                    if not last:
                        return True
                    assumed.add(last)
                    queue.append(last)
        return False

    assert additions and additions[-1] == []
    for i, c in enumerate(additions, 1):
        assert conflict(c), ("not RUP", i, c)
        remember(c)
    return True


def verify(key):
    cnf, assignments, counts = blocked(key)
    proof = (HERE / f"{key}.rup").read_text(encoding="ascii").splitlines()
    rows = [list(map(int, row.split())) for row in proof]
    assert all(
        c and c[-1] == 0 and all(0 < abs(x) <= 318 for x in c[:-1]) for c in rows
    )
    check_rup(cnf, [c[:-1] for c in rows])
    return {
        "model": key,
        "normalized_sign_tables": assignments,
        "variables": 318,
        "clauses_before_blocking": len(cnf) - len(assignments),
        "conditions": counts,
        "refutation_steps": len(rows),
        "unlisted_tables": "UNSAT (RUP verified)",
        "sha256": {
            p.name: sha256(p.read_bytes()).hexdigest()
            for p in (
                HERE / f"{key}.json",
                HERE / f"{key}.rup",
                HERE / "formula.py",
                HERE / "verify_rup.py",
            )
        },
    }


if __name__ == "__main__":
    all_results = []
    for key in TYPES:
        if len(sys.argv) > 1:
            assert data(key) == data(key, Path(sys.argv[1]))
        start = time.monotonic()
        result = verify(key)
        all_results.append(result)
        print(
            key,
            [x["positive"] for x in result["normalized_sign_tables"]],
            result["unlisted_tables"],
            round(time.monotonic() - start, 3),
            "s",
            flush=True,
        )
    (HERE / "certificates.json").write_text(
        json.dumps(all_results, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
