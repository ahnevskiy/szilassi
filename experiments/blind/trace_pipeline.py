"""Verify the pipeline controls by replaying every trial on CPU and GPU.

python -B -m experiments.blind.trace_pipeline --exe blind.exe --out traces

Optional --data DIR provides the six archived 7-<start>.json reports for
direct comparison in addition to the pinned hashes. No queue or DB is used.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import gc
import hashlib
import json
from pathlib import Path
import platform
from time import perf_counter_ns

from experiments.blind.benchmark_gpu import digest, mismatch, save
from experiments.blind.benchmark_pipeline import ARCHIVE, FIRST, SEED, SIZE
from experiments.blind.stream import SearchStream
from experiments.blind.verify import ALGORITHM, check, unique
from experiments.generator.benchmark_gpu import binary_info, cpu_name

CHUNK = 50000
EIGHT = "34c44553fae55e8911ad07b2fd8e40fc81d80d1011a34f52e7ae21d8aed8df14"


def validate(raw, config):
    # These short-lived JSON arrays are acyclic. Avoid repeatedly walking
    # hundreds of thousands of live lists during the decode of each chunk.
    enabled = gc.isenabled()
    gc.disable()
    try:
        part = json.loads(raw, object_pairs_hook=unique)
    finally:
        if enabled:
            gc.enable()
    rows = part.pop("trace")
    if part["algorithm"] != ALGORITHM or any(part[k] != v for k, v in config.items()):
        raise ValueError(f"wrong configuration at trial {config['start']}")
    if len(rows) != config["trials"]:
        raise ValueError(f"wrong trace length at trial {config['start'] + len(rows)}")
    hits = {hit["trial"]: hit["planes"] for hit in part["hits"]}
    counts = dict(degenerate=0, empty=0, found=0)
    for trial, row in enumerate(rows, config["start"]):
        planes, outcome = row["planes"], row["outcome"]
        if (row["trial"] != trial or len(planes) != config["faces"] or
                any(len(p) != 4 for p in planes) or outcome not in counts or
                (trial in hits) != (outcome == "found") or
                (trial in hits and planes != hits[trial])):
            raise ValueError(f"invalid trace at trial {trial}")
        counts[outcome] += 1
    if counts != part["counts"] or len(hits) != counts["found"]:
        raise ValueError(f"inconsistent counters in chunk starting at {config['start']}")
    return part


def replay(args, cpu, gpu, pool, config, first, size, expected):
    folder = args.out
    combined, chunks = None, []
    trace_hash = hashlib.sha256()
    for start in range(first, first + size, CHUNK):
        n = min(CHUNK, first + size - start)
        pending = pool.submit(gpu.block, start, n)
        left, cpu_log = cpu.block(start, n)
        right, gpu_log = pending.result()
        if left != right:
            mismatch(folder, left, right, "cpu-vs-gpu-trace")
        try:
            part = validate(left, dict(config, start=start, trials=n))
        except Exception:
            (folder / "mismatch-reference.json").write_bytes(left)
            (folder / "mismatch-actual.json").write_bytes(right)
            raise
        trace_hash.update(left)
        chunks.append(dict(start=start, trials=n, traceSHA256=digest(left), counts=part["counts"],
                           hits=len(part["hits"]), cpuLog=cpu_log, gpuLog=gpu_log))
        del pending, left, right
        # Preserve Go's field order, including all embeddings of a trial.
        if combined is None:
            combined = dict(part, trials=0, counts=dict.fromkeys(part["counts"], 0), hits=[])
        combined["trials"] += n
        combined["hits"].extend(part["hits"])
        for key, count in part["counts"].items():
            combined["counts"][key] += count

    plain = (json.dumps(combined, separators=(",", ":")) + "\n").encode()
    name = f"{config['faces']}-{first}.json"
    (folder / name).write_bytes(plain)
    original = None
    eight = Path(__file__).parent / "gpu" / "verified-8-10001.json"
    if config["faces"] == 8 and eight.is_file():
        original = eight.read_bytes()
    elif args.data is not None:
        original = (args.data / name).read_bytes()
    if original is not None and plain != original:
        mismatch(folder, original, plain, "archive-vs-merged")
    if digest(plain) != expected:
        if original is None:
            with SearchStream(args.exe, **config, backend="cpu", expected_sha256=cpu.sha256) as ref:
                original, _ = ref.block(first, size)
            if original != plain:
                mismatch(folder, original, plain, "whole-block-vs-merged")
        save(folder / "mismatch.json", dict(report=name, expectedSHA256=expected,
                                             actualSHA256=digest(plain)))
        raise ValueError(f"{name}: pinned SHA-256 mismatch")
    verified = check(combined)
    return dict(start=first, trials=size, counts=combined["counts"], hits=verified["verifiedHits"],
                byGenus=verified["byGenus"], coefficientsChecked=4 * config["faces"] * size,
                traceSHA256=trace_hash.hexdigest(), report=name, reportSHA256=expected,
                chunks=chunks, mismatches=0)


def audit(args):
    args.out.mkdir(parents=True, exist_ok=False)
    started = perf_counter_ns()
    info = binary_info(args.exe)
    result = dict(started=datetime.now().astimezone().isoformat(timespec="seconds"),
                  binary=info, cpu=cpu_name(), os=platform.platform(), python=platform.python_version(),
                  algorithm=ALGORITHM, chunkSize=CHUNK, controls=[],
                  method="Byte-identical CPU/GPU trace chunks. Block traceSHA256 hashes the "
                         "concatenated JSON lines including LF. Full reports are merged in trial "
                         "order, checked against archived SHA-256 and independently verified.")
    counts = Counter()
    trials = hits = coefficients = 0
    try:
        for faces, first, size, hashes in ((7, FIRST, SIZE, ARCHIVE), (8, 10001, 50000, [EIGHT])):
            config = dict(faces=faces, seed=SEED + faces - 7, bound=64, genus=-1)
            opts = dict(config, workers=12, trace=True, expected_sha256=info["sha256"])
            with (SearchStream(args.exe, **opts, backend="cpu") as cpu,
                  SearchStream(args.exe, **opts, backend="gpu") as gpu,
                  ThreadPoolExecutor(max_workers=1) as pool):
                group = dict(config=config, cpuArgs=cpu.args, gpuArgs=gpu.args,
                             device=gpu.device, driver=gpu.driver, blocks=[])
                result["controls"].append(group)
                for i, expected in enumerate(hashes):
                    block = replay(args, cpu, gpu, pool, config, first + i * size, size, expected)
                    group["blocks"].append(block)
                    counts.update(block["counts"])
                    trials += size
                    hits += block["hits"]
                    coefficients += block["coefficientsChecked"]
                    print("verified", block["report"], block["counts"], flush=True)
        result.update(mismatches=0, trials=trials, counts=dict(counts), hits=hits,
                      coefficientsChecked=coefficients)
    except Exception as exc:
        result["error"] = str(exc)
        raise
    finally:
        result["auditNs"] = perf_counter_ns() - started
        save(args.out / "audit.json", result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--exe", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--data", type=Path)
    audit(parser.parse_args())
