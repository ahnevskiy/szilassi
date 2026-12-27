"""Run a resumable blind search. Use a separate database per experiment.

python -B -m experiments.blind.queue --exe blind.exe --db run.db --faces 7 \
    --seed 2026122717 --start 1 --trials 100000 --block-size 10000
python -B -m experiments.blind.queue --db run.db --pause
python -B -m experiments.blind.queue --db run.db --exe blind.exe --resume
"""
import argparse
from contextlib import closing, contextmanager
import hashlib
import json
import os
from pathlib import Path
import sqlite3
from time import perf_counter
import zlib

from .pipeline import Pipeline, commit_block, open_db
from .stream import SearchStream
from .verify import ALGORITHM, LAST_TRIAL, unique


def _fingerprint(config, exe_sha):
    """Pin the plan and the Python implementation, including both verifiers."""
    digest = hashlib.sha256(json.dumps([config, exe_sha], sort_keys=True).encode())
    root = Path(__file__).resolve().parents[1]
    for name in ("blind/queue.py", "blind/stream.py", "blind/pipeline.py",
                 "blind/verify.py", "surfaces/verify.py"):
        digest.update(hashlib.sha256((root / name).read_bytes()).digest())
    return digest.hexdigest()


@contextmanager
def _lock(path):
    # One writer for the full lifetime of the run. Readers can use SQLite WAL.
    with path.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def _plan(args):
    opts = dict(faces=7, seed=0, start=1, genus=-1, bound=64, backend="gpu", workers=12,
                processes=3, window=4, validation_only=True, trials=None, block_size=None)
    opts.update({k: getattr(args, k) for k in opts if getattr(args, k) is not None})
    if opts["block_size"] is None:
        opts["block_size"] = 50000 if opts["faces"] == 8 else 500000
    if not opts["trials"] or not 1 <= opts["start"] <= LAST_TRIAL or not (
            1 <= opts["trials"] <= LAST_TRIAL-opts["start"]+1):
        raise ValueError("specify --trials and a range within 1..2^48")
    if min(opts["block_size"], opts["workers"], opts["window"]) < 1 or opts["processes"] < 0:
        raise ValueError("invalid block size, workers, processes or window")
    if opts["backend"] == "gpu" and (opts["faces"] not in (7, 8) or opts["bound"] != 64):
        raise ValueError("GPU requires 7 or 8 faces and bound 64")
    if not (0 <= opts["seed"] < 2**64 and 1 <= opts["bound"] <= 128 and opts["genus"] >= -1):
        raise ValueError("invalid seed, coefficient bound or genus")
    return opts


def saved_prefix(db, plan, sha):
    """Reject holes, modified reports and mixed runs before dispatching more work."""
    first = plan["start"]
    stop = first + plan["trials"]
    hits = 0
    for f, i, txt, blob in db.execute("SELECT f,first,meta,report FROM blocks ORDER BY f,first"):
        m = json.loads(txt, object_pairs_hook=unique)
        decoder = zlib.decompressobj()
        raw = decoder.decompress(blob)
        if not decoder.eof or decoder.unused_data:
            raise ValueError(f"invalid compressed report at trial {first}")
        r = json.loads(raw, object_pairs_hook=unique)
        n = min(plan["block_size"], stop-first)
        if (n <= 0 or f != plan["faces"] or i != first or m["start"] != i or m["trials"] != n
                or m["exeSha256"] != sha or m["sha256"] != hashlib.sha256(raw).hexdigest()
                or r["algorithm"] != ALGORITHM or r["start"] != i or r["trials"] != n
                or any(r[k] != plan[k] for k in ("seed", "faces", "bound", "genus"))
                or m["counts"] != r["counts"] or sum(r["counts"].values()) != n
                or m["hits"] != len(r["hits"]) or sum(m["byGenus"].values()) != m["hits"]):
            raise ValueError(f"inconsistent checkpoint at trial {first}")
        hits += m["hits"]
        first += n
    return first, hits


def _start(args, dbpath, pause):
    if args.resume:
        # Never initialize an unrelated database (including a legacy queue).
        with closing(sqlite3.connect(dbpath.as_uri()+"?mode=ro", uri=True)) as db:
            row = db.execute("SELECT config,exe_sha,fingerprint FROM blind_plan WHERE id=1").fetchone()
            if row is None:
                raise ValueError("missing search plan")
            plan, checksum = json.loads(row[0], object_pairs_hook=unique), row[1]
            if not isinstance(plan, dict) or _fingerprint(plan, checksum) != row[2]:
                raise ValueError("search plan or Python sources have changed")
            for k, v in plan.items():
                supplied = getattr(args, k)
                if supplied is not None and supplied != v:
                    raise ValueError(f"cannot change {k} on resume")
            with args.exe.open("rb") as fp:
                if hashlib.file_digest(fp, "sha256").hexdigest() != checksum:
                    raise ValueError("unexpected executable SHA-256")
            pause.unlink(missing_ok=True)
            first, hits = saved_prefix(db, plan, checksum)
    else:
        if dbpath.exists():
            raise FileExistsError(f"{dbpath} already exists, use --resume or a new database")
        plan = _plan(args)
        first, hits = plan["start"], 0
        checksum = None
        pause.unlink(missing_ok=True)
    end = plan["start"] + plan["trials"]
    if first == end:
        return dict(phase="complete", done=plan["trials"], hits=hits)
    stream_opts = {k: plan[k] for k in ("faces", "seed", "genus", "bound", "workers", "backend")}
    with SearchStream(args.exe, expected_sha256=checksum, **stream_opts) as stream:
        if not args.resume:
            dbpath.touch(exist_ok=False)
        with closing(open_db(dbpath)) as db, Pipeline(**{
                k: plan[k] for k in ("processes", "window", "validation_only")}) as pipe:
            if not args.resume:
                with db:
                    db.execute("CREATE TABLE blind_plan(id INTEGER PRIMARY KEY, config TEXT, "
                               "exe_sha TEXT, fingerprint TEXT)")
                    db.execute("INSERT INTO blind_plan VALUES (1,?,?,?)",
                               (json.dumps(plan), stream.sha256, _fingerprint(plan, stream.sha256)))

            def failure(start, raw):
                path = dbpath.with_name(f"{dbpath.name}.{start}.failure.json")
                if not path.exists():
                    path.write_bytes(raw)

            begun = perf_counter()
            saved = first
            blocks = pipe.run(stream, start=first, trials=end-first, stop=pause.exists,
                              on_failure=failure, **{k: plan[k] for k in
                              ("faces", "seed", "genus", "bound", "block_size")})
            with closing(blocks):
                for meta, blob in blocks:
                    if meta["start"] != saved:
                        raise ValueError(f"non-contiguous output at trial {saved}")
                    commit_block(db, plan["faces"], meta, blob)
                    saved += meta["trials"]
                    hits += meta["hits"]
                    print(json.dumps(dict(phase="committed", start=meta["start"], trials=meta["trials"],
                                          done=saved-plan["start"], goal=plan["trials"], hits=hits,
                                          trialsPerSecond=round((saved-first)/(perf_counter()-begun)))),
                          flush=True)
            return dict(phase="complete" if saved == end else "paused",
                        done=saved-plan["start"], hits=hits)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", type=Path, required=True)
    p.add_argument("--exe", type=Path)
    action = p.add_mutually_exclusive_group()
    action.add_argument("--resume", action="store_true")
    action.add_argument("--pause", action="store_true")
    p.add_argument("--backend", choices=("cpu", "gpu"))
    p.add_argument("--faces", type=int, choices=range(4, 9))
    for k in ("seed", "start", "trials", "block-size", "workers", "processes", "window", "bound", "genus"):
        p.add_argument("--"+k, type=int)
    p.add_argument("--full", dest="validation_only", action="store_false", default=None,
                   help="also calculate angles and extra surface metrics")
    args = p.parse_args(argv)
    path = args.db.resolve()
    pause = path.with_name(path.name+".pause")
    try:
        if args.pause:
            if not path.is_file():
                raise ValueError("queue database not found")
            pause.touch()
            return
        if args.exe is None:
            raise ValueError("expected --exe")
        path.parent.mkdir(parents=True, exist_ok=True)
        with _lock(path.with_name(path.name+".lock")):
            print(json.dumps(_start(args, path, pause)), flush=True)
    except (OSError, RuntimeError, ValueError, sqlite3.Error, zlib.error, KeyError, TypeError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
