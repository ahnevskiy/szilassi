"""Replay a small blind-planes-v1 report with a complete Go trace.

Run python -B -m experiments.blind.compare path-to-small-trace.json from
the repository root. Every trial is solved exhaustively, including those
reported as empty. This can be slow for eight planes or unrestricted genus.
"""

import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import sys

from experiments.surfaces.verify import require, unique
from .oracle import solve
from .verify import check, draw_planes


def compare(report):
    """Check all saved geometry, then compare every trial and solution set."""
    summary = check(report)
    start, size = report["start"], report["trials"]
    trace = report.get("trace")
    require(isinstance(trace, list) and len(trace) == size,
            f"expected a complete trace of {size} trials")

    # In general position each pair's edge endpoints lie on one line.
    # Nonoverlap forces consecutive pairings, so a vertex set determines
    # all edges and every simple face cycle up to reversal and rotation.
    saved = defaultdict(set)
    for hit in report["hits"]:
        trial = hit["trial"]
        key = tuple(sorted({v for cycle in hit["faces"].values() for v in cycle}))
        require(key not in saved[trial], f"trial {trial}: repeated vertex set")
        saved[trial].add(key)

    seen = set()
    counts = dict(degenerate=0, empty=0, found=0)
    total = 0
    for pos, entry in enumerate(trace):
        require(isinstance(entry, dict), f"trace[{pos}]: expected an object")
        trial = entry.get("trial")
        require(type(trial) is int and start <= trial < start + size and trial not in seen,
                f"trace[{pos}]: invalid or repeated trial {trial!r}")
        seen.add(trial)
        expected = draw_planes(report["seed"], trial, report["faces"], report["bound"])
        planes = entry.get("planes")
        require(planes == expected and all(type(x) is int for row in planes for x in row),
                f"trial {trial}: trace planes {planes!r} differ from replay {expected!r}")
        solutions = solve(expected, report["genus"])
        outcome = "degenerate" if solutions is None else "found" if solutions else "empty"
        require(entry.get("outcome") == outcome,
                f"trial {trial}: Go outcome {entry.get('outcome')!r}, oracle {outcome!r}")
        actual = saved.get(trial, set())
        wanted = solutions or set()
        if actual != wanted:
            raise ValueError(f"trial {trial}: missing {sorted(wanted-actual)}, "
                             f"unexpected {sorted(actual-wanted)}")
        counts[outcome] += 1
        total += len(wanted)
    require(counts == report["counts"], f"Go counts {report['counts']}, oracle {counts}")
    require(total == summary["verifiedHits"], "incorrect total number of solutions")
    return dict(algorithm=summary["algorithm"], seed=report["seed"], start=start,
                faces=report["faces"], bound=report["bound"], genus=report["genus"],
                verifiedTrials=len(seen), verifiedHits=total, counts=counts,
                byGenus=summary["byGenus"], differences=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    args = parser.parse_args()
    try:
        raw = args.report.read_bytes()
        result = compare(json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique))
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1
    result["sha256"] = hashlib.sha256(raw).hexdigest()
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
