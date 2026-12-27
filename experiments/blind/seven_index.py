"""Audit or export the compact index of the completed billion seven-plane draws.

python -B -m experiments.blind.seven_index
python -B -m experiments.blind.seven_index --db results.sqlite3 --out new.jsonl
"""
import argparse
from collections import Counter
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import zlib

from .verify import ALGORITHM, unique


INDEX = Path(__file__).with_name("seven-billion.jsonl")
CONFIG = dict(algorithm=ALGORITHM, seed=2026122717, faces=7, bound=64, genus=-1)
FIRST = 100001
EXPECTED = dict(degenerate=1064989, empty=998558337, found=376674)


def export(path):
    """Include the successful trial IDs and report digest, excluding machine metadata."""
    with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        for i, txt, blob in db.execute("SELECT first,meta,report FROM blocks WHERE f=7 ORDER BY first"):
            meta = json.loads(txt, object_pairs_hook=unique)
            raw = zlib.decompress(blob)
            report = json.loads(raw, object_pairs_hook=unique)
            digest = hashlib.sha256(raw).hexdigest()
            hits = [h["trial"] for h in report["hits"]]
            if (any(report[k] != v for k, v in CONFIG.items()) or report["start"] != i
                    or any(meta[k] != report[k] for k in ("start", "trials", "counts"))
                    or digest != meta["sha256"] or meta["hits"] != len(hits)
                    or meta["byGenus"] != ({"1": len(hits)} if hits else {})):
                raise ValueError(f"inconsistent source at {i}")
            yield dict(start=i, trials=report["trials"], counts=report["counts"],
                       sha256=digest, hits=hits)


def audit(rows):
    cursor = FIRST
    totals = Counter()
    blocks = 0
    for row in rows:
        stop = cursor + row["trials"]
        hits, counts = row["hits"], row["counts"]
        if (row["start"] != cursor or stop <= cursor or set(counts) != set(EXPECTED)
                or any(type(n) is not int or n < 0 for n in counts.values())
                or sum(counts.values()) != stop - cursor or len(hits) != counts["found"]
                or hits != sorted(set(hits)) or any(type(t) is not int or not cursor <= t < stop for t in hits)
                or len(bytes.fromhex(row["sha256"])) != 32):
            raise ValueError(f"inconsistent index at {cursor}")
        cursor = stop
        blocks += 1
        totals.update(counts)
    if blocks != 2019 or cursor != FIRST + 1000000000 or dict(totals) != EXPECTED:
        raise ValueError("unexpected totals for the seven-plane series")
    return dict(CONFIG, start=FIRST, trials=cursor-FIRST, blocks=blocks, counts=dict(totals))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if bool(args.db) != bool(args.out):
        parser.error("supply both --db and --out to export the historical run")
    if args.db:
        rows = list(export(args.db))
        summary = audit(rows)
        with args.out.open("xb") as writer:
            for row in rows:
                writer.write((json.dumps(row, separators=(",", ":")) + "\n").encode())
    else:
        with INDEX.open("rb") as reader:
            summary = audit(json.loads(line, object_pairs_hook=unique) for line in reader)
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
