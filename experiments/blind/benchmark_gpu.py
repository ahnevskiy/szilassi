"""Replay the blind search, then compare seven alternating CPU/GPU pairs.

Run from the root, with a frozen pre-port CPU binary if available:
python -B -m experiments.blind.benchmark_gpu --base base.exe --exe blind.exe \
    --faces 7 --out replay7

The CPU runs the original one-process-per-block command. The GPU stays open
between blocks. Both print the same report. Timing also includes a separate
one-shot comparison with GPU setup and teardown. No live database is used.
"""
import argparse
from collections import Counter
from datetime import datetime
import hashlib
from itertools import zip_longest
import json
from pathlib import Path
import platform
import re
from statistics import median
import subprocess
from time import perf_counter_ns

from experiments.blind.verify import check, unique
from experiments.generator.benchmark_gpu import cpu_name

# The pilot and one full queue block. These are replayed, never new samples.
CONTROLS = {7: [(1, 100000), (2400001, 500000)], 8: [(1, 10000), (10001, 50000)]}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def nanos(value):
    scales = {"s": 10**9, "ms": 10**6, "µs": 1000, "ns": 1, "m": 60*10**9, "h": 3600*10**9}
    parts = re.findall(r"([\d.]+)([a-zµ]+)", value)
    if not parts or "".join(n + u for n, u in parts) != value:
        raise ValueError(f"invalid Go duration {value!r}")
    return round(sum(float(n)*scales[u] for n, u in parts))


def mismatch(folder, left, right, mode):
    # Preserve the raw evidence first, even if a report is malformed.
    (folder / "mismatch-reference.json").write_bytes(left)
    (folder / "mismatch-actual.json").write_bytes(right)
    a, b = json.loads(left), json.loads(right)
    first = []
    for key in ("trace", "hits"):
        for x, y in zip_longest(a.get(key, []), b.get(key, [])):
            if x != y:
                first.extend(v["trial"] for v in (x, y) if v is not None)
                break
    trial = min(first, default=None)
    save(folder / "mismatch.json", dict(mode=mode, firstTrial=trial))
    raise RuntimeError(f"{mode}: first divergent trial {trial}, see {folder}")


def once(cmd):
    p = subprocess.run(cmd, capture_output=True)
    log = p.stderr.decode("utf-8", "replace").strip()
    if p.returncode:
        raise RuntimeError(f"{cmd[0]}: {log}")
    return p.stdout, log


def traced(folder, cpu, gpu, config):
    t = perf_counter_ns()
    reference, cpu_log = once(cpu + ["-trace"])
    candidate, gpu_log = once(gpu + ["-trace"])
    if reference != candidate:
        mismatch(folder, reference, candidate, "trace")
    del candidate
    # Compare every byte, then validate the shared trace in memory just once.
    data = json.loads(reference, object_pairs_hook=unique)
    if any(data[k] != v for k, v in config.items()) or len(data["trace"]) != config["trials"]:
        raise ValueError("wrong trace configuration or length")
    successful = {hit["trial"] for hit in data["hits"]}
    counts = Counter()
    for trial, row in enumerate(data.pop("trace"), config["start"]):
        planes, outcome = row["planes"], row["outcome"]
        if (row["trial"] != trial or len(planes) != config["faces"] or
                any(len(p) != 4 for p in planes) or (trial in successful) != (outcome == "found")):
            raise ValueError(f"invalid trace at trial {trial}")
        counts[outcome] += 1
    if counts != Counter(data["counts"]):
        raise ValueError("inconsistent trace counts")
    verified = check(data)
    plain = (json.dumps(data, separators=(",", ":")) + "\n").encode()
    name = f"verified-{config['faces']}-{config['start']}.json"
    (folder / name).write_bytes(plain)
    details = dict(config=config, cpuLog=cpu_log, gpuLog=gpu_log, counts=data["counts"],
                   hits=verified["verifiedHits"], byGenus=verified["byGenus"],
                   coefficientsChecked=config["trials"]*config["faces"]*4, mismatches=0,
                   traceSHA256=digest(reference), reportSHA256=digest(plain), report=name,
                   auditNs=perf_counter_ns()-t)
    print("verified", config, data["counts"], flush=True)
    return details, plain


def measured(call, folder, expected, mode):
    t = perf_counter_ns()
    raw, log = call()
    received = perf_counter_ns()
    data = json.loads(raw, object_pairs_hook=unique)
    check(data)  # same exact rational verifier as the queue
    end = perf_counter_ns()
    if raw != expected:
        mismatch(folder, expected, raw, mode)
    timing = dict(searchNs=nanos(re.search(r"elapsed=(\S+)", log)[1]),
                  wallNs=end-t, readAndCheckNs=end-received, log=log)
    if "dispatch=" in log:
        timing["dispatchNs"] = nanos(re.search(r"dispatch=(\S+)", log)[1])
    return timing


def warm_request(proc, request):
    proc.stdin.write(request)
    proc.stdin.flush()
    log = proc.stderr.readline().decode("utf-8", "replace").strip()
    if not log.startswith("elapsed="):
        raise RuntimeError(f"failed GPU request: {log}")
    raw = proc.stdout.readline()
    if not raw:
        raise RuntimeError("no response from GPU")
    return raw, log


def benchmark(args):
    folder, f = args.out, args.faces
    folder.mkdir(parents=True, exist_ok=False)
    base, exe = args.base or args.exe, args.exe
    seed = 2026122710 + f
    common = ["-faces", str(f), "-seed", str(seed), "-bound", "64", "-genus", "-1",
              "-workers", str(args.workers)]
    cpu, gpu = [str(base.resolve()), *common], [str(exe.resolve()), *common, "-backend", "gpu"]
    result = dict(started=datetime.now().astimezone().isoformat(timespec="seconds"),
                  cpu=cpu_name(), os=platform.platform(), python=platform.python_version(),
                  go=subprocess.check_output(["go", "version"], text=True).strip(),
                  cpuSHA256=digest(base.read_bytes()), gpuSHA256=digest(exe.read_bytes()),
                  cpuArgs=cpu[1:], gpuArgs=gpu[1:], controls=[], pairs=[],
                  method="Frozen CPU CLI per block vs persistent GPU -stream. "
                         "searchNs includes CPU completion. wallNs includes JSON and rational check, "
                         "excludes report comparison, compression and database. One-shot includes setup.")
    for start, n in CONTROLS[f]:
        config = dict(faces=f, seed=seed, bound=64, genus=-1, start=start, trials=n)
        span = ["-start", str(start), "-trials", str(n)]
        record, expected = traced(folder, cpu+span, gpu+span, config)
        result["controls"].append(record)
    # The final control is the timed block. One-shot includes process and GPU setup.
    result["oneShot"] = {key: measured(lambda: once(cmd+span), folder, expected, key)
                         for key, cmd in (("cpu", cpu), ("gpu", gpu))}
    req = (json.dumps(dict(start=start, trials=n)) + "\n").encode()
    with subprocess.Popen(gpu+["-stream"], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE) as proc:
        try:
            init = proc.stderr.readline().decode("utf-8", "replace").strip()
            if not init.startswith("gpu="):
                raise RuntimeError(init)
            result["device"] = init
            calls = dict(cpu=lambda: once(cpu+span), gpu=lambda: warm_request(proc, req))
            for i in range(-1, 7):
                order = ["gpu", "cpu"] if i >= 0 and i % 2 else ["cpu", "gpu"]
                pair = dict(order=order)
                for key in order:
                    pair[key] = measured(calls[key], folder, expected, key)
                if i < 0:
                    result["warmup"] = pair
                else:
                    result["pairs"].append(pair)
                print(i, order, "wall ms", *(round(pair[k]["wallNs"]/1e6) for k in ("cpu", "gpu")),
                      flush=True)
                save(folder / "audit.json", result)
        finally:
            proc.stdin.close()
        if proc.wait() != 0:
            raise RuntimeError(proc.stderr.read().decode("utf-8", "replace"))
    result["medians"] = {}
    for key in ("searchNs", "wallNs"):
        m = {k: median(p[k][key] for p in result["pairs"]) for k in ("cpu", "gpu")}
        m.update(speedup=m["cpu"]/m["gpu"], cpuTrialsSec=10**9*n/m["cpu"],
                 gpuTrialsSec=10**9*n/m["gpu"])
        result["medians"][key] = m
    result["finished"] = datetime.now().astimezone().isoformat(timespec="seconds")
    save(folder / "audit.json", result)
    print(result["medians"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", type=Path, help="frozen blind CPU executable (default: --exe on CPU)")
    parser.add_argument("--exe", type=Path, required=True)
    parser.add_argument("--faces", type=int, choices=CONTROLS, required=True)
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--out", type=Path, required=True, help="new directory for the raw reports and audit")
    benchmark(parser.parse_args())
