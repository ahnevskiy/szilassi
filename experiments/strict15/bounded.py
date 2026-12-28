"""Run a reproducible, conflict-bounded SAT diagnostic. Never treat UNKNOWN
as evidence against a map. An UNSAT answer needs a separately checked proof.
Requires python-sat 1.9.dev28 in a separate environment.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import time

from pysat import __version__
from pysat.formula import CNF
from pysat.solvers import Solver


def trial(params):
    path, limit, solver, out = params
    cnf = CNF(from_file=str(path))
    start = time.perf_counter()
    evidence = None
    with Solver(name=solver, bootstrap_with=cnf.clauses) as engine:
        engine.conf_budget(limit)
        val = engine.solve_limited()
        stats = engine.accum_stats()
        if val is True:
            model = engine.get_model()
            bits = set(model)
            if any(-x in bits for x in bits) or not all(
                    any(x in bits for x in c) for c in cnf.clauses):
                raise ValueError(f"{path}: model verification failed")
            evidence = path.stem + ".model"
            (out / evidence).write_text(" ".join(map(str, model)) + " 0\n", encoding="ascii", newline="\n")
    elapsed = time.perf_counter() - start
    return dict(name=path.stem, digest=sha256(path.read_bytes()).hexdigest(),
                solver=solver, pysat=__version__, budget=limit, stats=stats,
                status={None: "UNKNOWN", False: "UNSAT-unverified", True: "SAT-verified"}[val],
                model=evidence, seconds=round(elapsed, 4), variables=cnf.nv, clauses=len(cnf.clauses))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cnfs", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--solver", default="cadical195")
    parser.add_argument("--conflicts", type=int, default=80000)
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    names = ["tetrahedron", "szilassi"] + [f"{i:02}" for i in range(1, 17)]
    jobs = [(args.cnfs / (name + ".cnf"), args.conflicts, args.solver, args.out) for name in names]
    with ProcessPoolExecutor(args.workers) as pool:
        for record in pool.map(trial, jobs):
            (args.out / (record["name"] + ".json")).write_text(
                json.dumps(record, sort_keys=True, indent=2) + "\n", encoding="ascii", newline="\n")
            print(record["name"], record["status"], record["stats"]["conflicts"],
                  record["seconds"], flush=True)


if __name__ == "__main__":
    main()
