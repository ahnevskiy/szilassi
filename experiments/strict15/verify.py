"""Replay all 64 proofs from the catalogue without installing a SAT solver.

Each proof is textual DRUP. Reconstruct the CNF from the pinned input, not a
supplied formula. For --relaxed, four cases have Boolean models instead.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import tempfile

if __package__:
    from . import audit, checkrup, rotations, transport
else:
    import audit, checkrup, rotations, transport


def verify_model(inst, path):
    raw = path.read_bytes()
    model = set(map(int, raw.split()))
    audit.require({abs(x) for x in model} == set(range(1, len(inst.ids)+1)),
                  "wrong model variables")
    audit.require(not any(-x in model for x in model), "contradictory literals")
    audit.require(all(not model.isdisjoint(row) for row in inst.rows), "clause failed")
    return dict(verified="SAT", variables=len(inst.ids), clauses=len(inst.rows),
                model_sha256=sha256(raw).hexdigest())


def verify_one(params):
    row, p, name, directory, relaxed, sat = params
    inst = rotations.RotationTest(row, p).build(chords=not relaxed)
    if sat:
        record = verify_model(inst, directory / (name + ".model"))
    else:
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "expected.cnf"
            inst.write(path)
            record = checkrup.check(path, directory / (name + ".drup"))
    return dict(case=name, generator=p, **record)


def jobs(directory, relaxed):
    for name in ("tetrahedron", "szilassi"):
        n, word, _ = audit.model_words(name)
        yield dict(audit.reconstruct(n, word), word=word), list(range(n)), name, directory, relaxed, True
    for row in audit.run()["maps"]:
        # Reconstruct the complete group directly on the original labels.
        dual = transport.Dual(15, [tuple(int(c, 16) for c in tri) for tri in row["word"].split()])
        group = sorted(transport.transports(dual, dual))
        flags = row["minimizingFlags"]
        second = {tuple(int(s[flags[0].index(x)], 16) for x in audit.DIGITS) for s in flags}
        audit.require(len(group) == len(second) == 5 and set(group) == second, "groups differ")
        audit.require(group[0] == tuple(range(15)), "identity missing")
        for idx, p in enumerate(group[1:], 1):
            audit.require(len(rotations.powers(p)) == 5 and all(k != v for k,v in enumerate(p)),
                          "unexpected action")
            name = f"{row['id']:02}-{idx}"
            sat = relaxed and name in ("08-1", "08-3", "16-1", "16-3")
            yield row, p, name, directory, relaxed, sat


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--relaxed", action="store_true")
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    with ProcessPoolExecutor(args.workers) as pool:
        result = list(pool.map(verify_one, jobs(args.directory, args.relaxed)))
    audit.require(len(result) == len({row["case"] for row in result}) == 66, "incomplete run")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
