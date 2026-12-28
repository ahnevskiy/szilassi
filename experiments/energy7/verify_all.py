"""Replay notes 41–46 in temporary storage, using the checked-out sources.

Run python -B experiments/energy7/verify_all.py --grid for the full check.
The --grid comparison includes all floating-point trajectories and the Node
version, so use the environment in Note 46 to compare the archived digests.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
DIGESTS = {
    "grid.json": "8f89636a0a5dbb122f668ebd51eb18cbf8fedb7ff9c60fb3bb8d33f560f493ff",
    "events.json": "10c9424287dd829c4c013e207bb2aabe8139858cf37aef1b592783da35e4e81a",
    "zero.json": "e960d73617282ba9195af334f631926793df20ad78eb1e5d909c99be41dbba5c",
}


def run(work, args):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=os.pathsep.join(map(str, (work, REPO))),
               SOURCE=str(REPO), GOMAXPROCS="3", OPENBLAS_NUM_THREADS="1")
    env.pop("PYTHONOPTIMIZE", None)
    for folder in ("", "flow", "bounds", "global", "sym"):
        (work / folder).mkdir(exist_ok=True)
        for path in (ROOT / folder).iterdir():
            if path.is_file() and path.suffix in (".go", ".py", ".cjs", ".csv", ".json"):
                shutil.copyfile(path, work / folder / path.name)

    def check(file, *options, stdout=None, result=None):
        target = work / file
        command = {".go": ["go", "run"], ".py": [sys.executable, "-B"],
                   ".cjs": ["node"]}[target.suffix] + [str(target), *options]
        print("Checking", file, *options, flush=True)
        if result:
            # No stale result may stand in for the computation being tested.
            (work / result).unlink(missing_ok=True)
        output = subprocess.check_output(command, cwd=REPO, env=env, timeout=360)
        if stdout:
            assert output.decode("utf8").splitlines() == (ROOT / stdout).read_text("utf8").splitlines(), stdout
        if result:
            actual = json.loads((work / result).read_bytes())
            if result in DIGESTS:
                normalized = json.dumps(actual, sort_keys=True, separators=(",", ":"))
                assert hashlib.sha256(normalized.encode()).hexdigest() == DIGESTS[result], (
                    f"Trajectory mismatch in {result}. Check the Node version and platform in Note 46."
                )
            else:
                assert actual == json.loads((ROOT / result).read_bytes()), result

    check("global/certify.go")
    check("global/certify.go", "-alt")
    for file in ("bounds/certify", "flow/review_cert", "bounds/basic"):
        check(file + ".py")
    check("flow/flow.py", stdout="flow/certificate.json")
    check("flow/flow.py", "--matrix", stdout="flow/matrix.csv")
    check("flow/independent.py")
    check("flow/projected.py", stdout="flow/projected.json")
    check("flow/review_projection.cjs")
    for file in ("symmetry", "rank", "check", "signcheck", "signcheck2"):
        check(f"sym/{file}.py")
    check("paths.py", "--save", result="path-samples.json")
    check("asym.py", "--save", result="asym-samples.json")
    check("flow/review_limits.py")
    if args.grid:
        check("grid.cjs", result="grid.json")
        check("events.cjs", result="events.json")
        check("zero.cjs", result="zero.json")
        check("zero_verify.py", "--save", result="zero-verified.json")
        check("grid_verify.py", "--save", result="grid-verified.json")
    if args.fit:
        check("dualopt.py", "open", "28", "5", result="explore-open.json")
    print("All requested checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions are part of the proof. Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", action="store_true", help="repeat 144 starts and 18 continuations")
    parser.add_argument("--fit", action="store_true", help="repeat 28 exploratory fits (platform dependent)")
    with tempfile.TemporaryDirectory(prefix="energy7-") as directory:
        run(Path(directory), parser.parse_args())
