"""Replay archived blind-planes-v1 reports or time GPU through SQLite commit.

python -B -m experiments.blind.benchmark_pipeline --mode replay --exe blind.exe --out replay
python -B -m experiments.blind.benchmark_pipeline --mode gpu --exe blind.exe --out pipeline

Pass --data DIR to read the original JSON files. Otherwise regenerate them on
the CPU outside the timed section. Each run uses a new output directory. Neither
mode opens the production database or adds to the experiment's sample.
"""
import argparse
from contextlib import ExitStack, closing
from datetime import datetime
import json
from pathlib import Path
import platform
import sqlite3
from statistics import median
from time import perf_counter_ns
import zlib

from experiments.blind.benchmark_gpu import digest, mismatch, once, save
from experiments.blind.pipeline import Pipeline, commit_block, open_db
from experiments.blind.verify import check, unique
from experiments.generator.benchmark_gpu import binary_info, cpu_name

FIRST, SIZE, SEED = 875900001, 500000, 2026122717
CONFIG = dict(faces=7, seed=SEED, bound=64, genus=-1)
SEARCH = ["-faces", "7", "-seed", str(SEED), "-bound", "64", "-genus", "-1", "-workers", "12"]
ARCHIVE = (
    "3c17c171ac9294a3078b430e6462704fdb3e03b87a5c1c65928087fd0bd29159",
    "e2d79f6fa3c02c482869a03a023f05a3967ae5fca95c1acac648f3f3a40c53b2",
    "f3cdd3c9f8b921c3b2b9c567c5619a8ec4b5e585976427469cd30e8e7a06860b",
    "7be6232fce37a9bcf8a7773889e2550ea4cf48eed7cfd4cc135c82965a5a1641",
    "526c419a07bf107afae5387a72db50f7105e777fbadd635134b14794f2a689ce",
    "f41586c53490343425d3de3df675aa68f6c2fda9949d9b0b8bc5ab46c3b0b511",
)
BASE = dict(processes=0, window=1, validation_only=False)
PARALLEL = dict(processes=3, window=4, validation_only=False)
VARIANTS = {
    "replay": dict(base=BASE, lean=dict(BASE, validation_only=True), parallel=PARALLEL,
                   combined=dict(PARALLEL, validation_only=True)),
    "gpu": dict(base=BASE, overlap=dict(processes=1, window=2, validation_only=False),
                combined=dict(PARALLEL, validation_only=True)),
}


def controls(args):
    """Pin input bytes and check the same models by full independent verification."""
    data, summaries = {}, []
    if args.data is None:
        (args.out / "data").mkdir()
    for i, expected in enumerate(ARCHIVE[:args.blocks]):
        first = FIRST + i * SIZE
        filename = f"7-{first}.json"
        if args.data is not None:
            raw = (args.data / filename).read_bytes()
        else:
            raw, _ = once([str(args.exe.resolve()), *SEARCH, "-backend", "cpu",
                           "-start", str(first), "-trials", str(SIZE)])
            (args.out / "data" / filename).write_bytes(raw)
        if digest(raw) != expected:
            raise ValueError(f"{filename}: archive SHA-256 mismatch before timing")
        report = json.loads(raw, object_pairs_hook=unique)
        verified = check(report)
        data[first] = raw
        summaries.append(dict(start=first, trials=SIZE, counts=report["counts"],
                              hits=verified["verifiedHits"], byGenus=verified["byGenus"],
                              sha256=expected))
    return data, summaries


class Replay:
    """Feed the production worker unchanged bytes. Synthetic search time is ignored."""
    device, driver = "replay", "offline"

    def __init__(self, data, exe, sha):
        self.data = data
        self.sha256 = sha
        self.args = [exe.name, *SEARCH, "-backend", "gpu", "-stream"]

    def block(self, start, trials):
        if trials != SIZE:
            raise ValueError("unexpected replay block size")
        return self.data[start], "elapsed=1ms dispatch=1ms"


def compare(rows, data, summaries, folder, mode):
    """Check only after the timed section, reading back committed bytes in GPU mode."""
    if len(rows) != len(summaries):
        save(folder / "mismatch-blocks.json",
             dict(mode=mode, expected=summaries, actual=[meta for meta, _ in rows]))
        raise ValueError(f"{mode}: wrong block count")
    timings = []
    for (meta, compressed), expected in zip(rows, summaries):
        first = expected["start"]
        actual = zlib.decompress(compressed)
        if data[first] != actual:
            mismatch(folder, data[first], actual, f"{mode}, start={first}")
        if any(meta[k] != v for k, v in expected.items()):
            save(folder / "mismatch-blocks.json", dict(mode=mode, expected=expected, actual=meta))
            raise ValueError(f"{mode}: metadata mismatch at block {first}")
        timing = dict(start=first, verifySeconds=meta["verifySeconds"])
        if mode == "gpu":
            timing["searchSeconds"] = meta["elapsed"]
        timings.append(timing)
    return timings


def measure(args, pipe, stream, tag, data, summaries):
    def failed(first, raw):
        # A bad output can fail verification before it reaches the writer.
        (args.out / "mismatch-reference.json").write_bytes(data[first])
        (args.out / "mismatch-actual.json").write_bytes(raw)
        save(args.out / "failure.json", dict(run=tag, firstBlock=first))

    params = dict(CONFIG, start=FIRST, trials=args.blocks * SIZE, block_size=SIZE,
                  on_failure=failed)
    if args.mode == "replay":
        t = perf_counter_ns()
        rows = list(pipe.run(stream, **params))
        wall = perf_counter_ns() - t
    else:
        with closing(open_db(args.out / f"{tag}.sqlite3")) as db:
            t = perf_counter_ns()
            for meta, blob in pipe.run(stream, **params):
                commit_block(db, 7, meta, blob)
            wall = perf_counter_ns() - t
            if db.in_transaction:
                raise RuntimeError("uncommitted data at end of timed section")
            rows = []
            for first, txt, blob in db.execute("SELECT first,meta,report FROM blocks WHERE f=7 ORDER BY first"):
                meta = json.loads(txt, object_pairs_hook=unique)
                if meta["start"] != first:
                    raise ValueError(f"database key disagrees with block {first}")
                rows.append((meta, blob))
    blocks = compare(rows, data, summaries, args.out, args.mode)
    return dict(wallNs=wall, blocks=blocks)


def benchmark(args):
    args.out.mkdir(parents=True, exist_ok=False)
    variants = VARIANTS[args.mode]
    data, summaries = controls(args)
    exe = binary_info(args.exe)
    hits = sum(s["hits"] for s in summaries)
    root = Path(__file__).resolve().parents[2]
    sources = ["experiments/blind/" + s for s in
               ("benchmark_pipeline.py", "pipeline.py", "stream.py", "verify.py")]
    sources.append("experiments/surfaces/verify.py")
    result = dict(started=datetime.now().astimezone().isoformat(timespec="seconds"),
                  mode=args.mode, cpu=cpu_name(), os=platform.platform(),
                  python=platform.python_version(), sqlite=sqlite3.sqlite_version, executable=exe,
                  sources={s: digest((root / s).read_bytes()) for s in sources if (root / s).is_file()},
                  config=dict(CONFIG, start=FIRST, trials=args.blocks*SIZE, workers=12),
                  controls=summaries, hits=hits, variants=variants, runs=[],
                  method="Persistent workers, one complete warmup, seven alternating sequences. "
                         "Includes JSON, exact geometric checks, IPC, compression and ordered delivery. "
                         "GPU mode also includes GPU + Go and individual SQLite commits. "
                         "Excludes stream and database setup, readback and comparisons. "
                         "Verification times on separate processes may overlap.")
    with ExitStack() as stack:
        if args.mode == "gpu":
            from experiments.blind.stream import SearchStream
            stream = stack.enter_context(SearchStream(args.exe, faces=7, seed=SEED, workers=12,
                                                      backend="gpu", expected_sha256=exe["sha256"]))
            result.update(device=stream.device, driver=stream.driver, init=stream.init, args=stream.args)
        else:
            stream = Replay(data, args.exe, exe["sha256"])
        pipes = {name: stack.enter_context(Pipeline(**options)) for name, options in variants.items()}
        for i in range(-1, 7):
            order = list(variants)
            if i >= 0 and i % 2:
                order.reverse()
            row = dict(order=order)
            for name in order:
                row[name] = measure(args, pipes[name], stream, f"run{i}-{name}", data, summaries)
            if i < 0:
                result["warmup"] = row
            else:
                result["runs"].append(row)
            save(args.out / "audit.json", result)
            print(i, "ms", {name: round(row[name]["wallNs"]/1e6) for name in order}, flush=True)

    times = {name: median(row[name]["wallNs"] for row in result["runs"]) for name in variants}
    result["medians"] = {}
    for name, ns in times.items():
        m = dict(wallNs=ns, speedup=times["base"]/ns, modelsPerSecond=hits*1e9/ns)
        if args.mode == "gpu":
            m["trialsPerSecond"] = args.blocks*SIZE*1e9/ns
        result["medians"][name] = m
    result.update(mismatches=0, finished=datetime.now().astimezone().isoformat(timespec="seconds"))
    save(args.out / "audit.json", result)
    print(result["medians"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=VARIANTS, required=True)
    parser.add_argument("--data", type=Path, help="directory of archived reports; default: regenerate on CPU")
    parser.add_argument("--exe", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True, help="new directory for audit and scratch databases")
    parser.add_argument("--blocks", type=int, choices=(3, 6), default=6)
    benchmark(parser.parse_args())
