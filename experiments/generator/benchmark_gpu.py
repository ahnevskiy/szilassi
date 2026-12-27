"""Compare two built szilassi commands on the same series C trials.

python -B -m experiments.generator.benchmark_gpu --cpu cpu.exe --gpu gpu.exe \
    --output standard.json --save-reports replay

The CPU executable may be a pre-GPU snapshot. The GPU executable must support
-backend gpu and -gpu-check. The full trace check runs outside the timed pairs.
"""

import argparse
from datetime import datetime
import hashlib
import json
from pathlib import Path
import platform
import shutil
from statistics import median
import subprocess
import tempfile
from time import perf_counter_ns


PROFILES = {"standard": (65, 121, "1/5"), "high": (257, 257, "3/32")}
OUTCOMES = {"contour_failed", "singular_triple", "fourth_plane",
            "self_intersection", "extra_contact", "embedded"}
BACKENDS = ("cpu", "gpu")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def binary_info(path):
    with path.open("rb") as stream:
        info = {"sha256": hashlib.file_digest(stream, "sha256").hexdigest()}
    if shutil.which("go"):
        version = subprocess.run(["go", "version", path], capture_output=True)
        if not version.returncode:
            info["go"] = version.stdout.decode("utf-8", "replace").split()[-1]
    return info


def cpu_name():
    if platform.system() == "Windows":
        import winreg
        key = r"HARDWARE\DESCRIPTION\System\CentralProcessor\0"
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key) as cpu:
            return winreg.QueryValueEx(cpu, "ProcessorNameString")[0].strip()
    return platform.processor() or platform.machine()


def validate(report, expected, backend, check):
    if canonical({k: report[k] for k in expected}) != canonical(expected):
        raise ValueError(f"{backend}: wrong search parameters")
    n, counts, solutions = report["attempts"], report["counts"], report["solutions"]
    if (counts.keys() != OUTCOMES or sum(counts.values()) != n
            or any(type(v) is not int or v < 0 for v in counts.values())):
        raise ValueError(f"{backend}: invalid outcome counts")
    if not isinstance(solutions, list) or len(solutions) != counts["embedded"]:
        raise ValueError(f"{backend}: incorrect solution count")
    last = 0
    for model in solutions:
        i = model["index"]
        if type(i) is not int or not last < i <= n or model["series"] != "C":
            raise ValueError(f"{backend}: invalid or unordered solution at {i}")
        if not {"planes", "tilts", "contour"} <= model.keys():
            raise ValueError(f"{backend}: incomplete solution at C:{i}")
        last = i
    if type(report["totalNs"]) is not int or report["totalNs"] <= 0:
        raise ValueError(f"{backend}: invalid timer")
    if type(report["workers"]) is not int or report["workers"] <= 0:
        raise ValueError(f"{backend}: invalid worker count")
    gpu = report.get("gpu")
    if backend == "cpu":
        if gpu is not None:
            raise ValueError("the CPU reference used a GPU")
        return
    if not gpu or type(gpu["verified"]) is not int or gpu["verified"] != (n if check else 0):
        raise ValueError("GPU verification coverage does not match the requested mode")
    if (not all(isinstance(gpu[k], str) and gpu[k] for k in ("device", "driver", "kernelSHA256"))
            or type(gpu["batch"]) is not int or gpu["batch"] <= 0
            or type(gpu["initNs"]) is not int or gpu["initNs"] < 0):
        raise ValueError("incomplete GPU metadata")


def run(args, expected, backend, *, check=False):
    cmd = [getattr(args, backend), "-profile", args.profile, "-seed", str(args.seed),
           "-attempts", str(args.attempts), "-workers", str(args.workers)]
    if backend == "gpu":
        cmd += ["-backend", "gpu"]
    if check:
        cmd.append("-gpu-check")
    with tempfile.TemporaryDirectory(prefix="szilassi-bench-") as tmp:
        start = perf_counter_ns()
        proc = subprocess.run([*cmd, "-dir", tmp], capture_output=True)
        wall = perf_counter_ns() - start
        if proc.returncode:
            for path in Path(tmp).glob("*.mismatch.json"):
                shutil.copyfile(path, args.output.with_suffix(".mismatch.json"))
            raise ValueError(f"{backend}: {proc.stderr.decode('utf-8', 'replace').strip()}")
        files = list(Path(tmp).glob("search-*.json"))
        if len(files) != 1:
            raise ValueError(f"{backend}: expected one search report, got {len(files)}")
        report = json.loads(files[0].read_bytes())
    validate(report, expected, backend, check)
    times = {"totalNs": report["totalNs"], "wallNs": wall}
    if backend == "gpu":
        times["initNs"] = report["gpu"]["initNs"]
    return report, times


def compare(reference, report, output):
    if (reference["counts"] != report["counts"]
            or canonical(reference["solutions"]) != canonical(report["solutions"])):
        # Preserve both complete sets even if only one model differs.
        path = output.with_suffix(".mismatch.json")
        save(path, {"reference": reference, "actual": report})
        raise ValueError(f"counts or ordered models differ, see {path}")


def benchmark(args):
    grid, levels, step = PROFILES[args.profile]
    expected = dict(profile=args.profile, seed=str(args.seed), attempts=args.attempts,
                    grid=grid, tiltLevels=levels, tiltStep=step, random="counter-v1")
    binaries = {k: binary_info(getattr(args, k)) for k in BACKENDS}
    started = datetime.now().astimezone().isoformat(timespec="seconds")
    # Full-size warmups. The trace can use smaller batches than ordinary searches.
    reference, _ = run(args, expected, "cpu")
    verified, _ = run(args, expected, "gpu", check=True)
    compare(reference, verified, args.output)
    warm, _ = run(args, expected, "gpu")
    compare(reference, warm, args.output)
    device_keys = ("device", "driver", "kernelSHA256")
    device = {k: warm["gpu"][k] for k in device_keys}
    if any(verified["gpu"][k] != v for k, v in device.items()):
        raise ValueError("the verification run used a different GPU or kernel")
    device["batch"] = warm["gpu"]["batch"]
    workers = {"cpu": reference["workers"], "gpu": warm["workers"]}
    print(f"Verified {args.attempts} trials, {len(reference['solutions'])} solutions", flush=True)

    pairs = []
    last = {}
    for i in range(args.repeats):
        order = BACKENDS if i % 2 == 0 else BACKENDS[::-1]
        pair = {"order": order}
        for backend in order:
            report, pair[backend] = run(args, expected, backend)
            compare(reference, report, args.output)
            if workers[backend] != report["workers"]:
                raise ValueError(f"{backend}: worker count changed")
            if backend == "gpu" and any(report["gpu"][k] != v for k, v in device.items()):
                raise ValueError("GPU, driver, kernel or batch changed")
            last[backend] = report
        pairs.append(pair)
        print(f"Pair {i + 1}/{args.repeats}", *(f"{k} {pair[k]['totalNs']/1e6:.2f} ms"
                                              for k in order), flush=True)

    if any(binary_info(getattr(args, k)) != binaries[k] for k in BACKENDS):
        raise ValueError("executable changed during benchmark")
    medians = {k: {metric: median(p[k][metric] for p in pairs) for metric in pairs[0][k]}
               for k in BACKENDS}
    speedup = {k: medians["cpu"][k] / medians["gpu"][k] for k in ("totalNs", "wallNs")}
    if args.save_reports:
        for backend in BACKENDS:
            save(args.save_reports / f"{backend}.json", last[backend])
    solutions = reference["solutions"]
    save(args.output, dict(
        started=started, cpu=cpu_name(), gpu=device, binaries=binaries, **expected,
        workersRequested=args.workers, workers=workers, repeats=args.repeats,
        checked=verified["gpu"]["verified"], differences=0, counts=reference["counts"],
        hitIndices=[m["index"] for m in solutions],
        solutionsSHA256=hashlib.sha256(canonical(solutions).encode()).hexdigest(),
        pairs=pairs, medians=medians, speedup=speedup,
    ))
    print(f"Median speedup {speedup['totalNs']:.2f}x search, {speedup['wallNs']:.2f}x process")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in BACKENDS:
        parser.add_argument("--" + name, required=True, type=Path)
    parser.add_argument("--profile", choices=PROFILES, default="standard")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--attempts", type=int, default=1 << 24)
    parser.add_argument("--workers", type=int, default=12)
    parser.add_argument("--repeats", type=int, default=7)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--save-reports", type=Path, help="directory for the last measured pair")
    args = parser.parse_args()
    if not 1 <= args.attempts <= 1 << 32 or not -(1 << 63) <= args.seed < 1 << 63:
        parser.error("attempts must be in [1, 2^32] and seed must be signed int64")
    if args.workers <= 0 or args.repeats <= 0:
        parser.error("workers and repeats must be positive")
    try:
        args.cpu, args.gpu = args.cpu.resolve(strict=True), args.gpu.resolve(strict=True)
        destinations = [args.output, args.output.with_suffix(".mismatch.json")]
        if args.save_reports:
            destinations += [args.save_reports / f"{k}.json" for k in BACKENDS]
        paths = {path.resolve() for path in destinations}
        if len(paths) != len(destinations) or {args.cpu, args.gpu} & paths:
            parser.error("report paths must be distinct and cannot overwrite either executable")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        benchmark(args)
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
