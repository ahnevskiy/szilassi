"""Replay notes 47–54 in a private temporary directory.

From the repository root:
    python -B experiments/curvature9/replay.py
    python -B experiments/curvature9/replay.py --full

The first command verifies the supplied rational estimates without SymPy.
The second also reconstructs those estimates and checks all polar angles.
"""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
FOLDERS = ("combinatorics", "stretch", "energy")
EXPECTED = ROOT / "expected.json"


def fingerprint(path):
    """Hash mathematical content in a platform-independent representation."""
    value = json.loads(path.read_bytes())

    # Script and upstream file hashes depend on layout and line endings.
    # Work done during propagation can depend on the iteration order of sets.
    def clean(x):
        if isinstance(x, dict):
            return {
                k: clean(v)
                for k, v in x.items()
                if k
                not in {
                    "sha256",
                    "source_sha256",
                    "gap_json_sha256",
                    "facts_propagated",
                }
            }
        if isinstance(x, list):
            return [clean(v) for v in x]
        return x

    data = json.dumps(
        clean(value), sort_keys=True, separators=(",", ":"), allow_nan=False
    )
    return hashlib.sha256(data.encode("ascii")).hexdigest()


def prepare(work, full):
    for sub in ("", *FOLDERS):
        (work / sub).mkdir(exist_ok=True)
        for file in (ROOT / sub).iterdir():
            if file.suffix in (".py", ".rup") or file.name in (
                "complete8.json",
                "types8.json",
            ):
                shutil.copyfile(file, work / sub / file.name)
    for name in ("mizhaev.json", "rost-vigh.json"):
        shutil.copyfile(
            REPO / "experiments/surfaces/models" / name, work / "combinatorics" / name
        )
    if not full:
        shutil.copyfile(ROOT / "energy/gap.json", work / "energy/gap.json")


def verify(work, full):
    prepare(work, full)
    env = dict(
        os.environ,
        PYTHONPATH=os.pathsep.join(map(str, [work, REPO])),
        PYTHONUTF8="1",
        PYTHONDONTWRITEBYTECODE="1",
    )
    env.pop("PYTHONOPTIMIZE", None)

    def run(script, *args):
        print(f"Checking {script}", flush=True)
        result = subprocess.run(
            [sys.executable, "-B", *([] if full else ["-S"]), str(work / script), *args],
            cwd=REPO,
            env=env,
            stdout=subprocess.PIPE,
            encoding="utf-8",
        )
        if result.returncode:
            print(result.stdout)
        result.check_returncode()

    run("measure.py")
    run("combinatorics/verify_rup.py", "experiments/surfaces/models")
    for script in (
        "combinatorics/contact",
        "stretch/audit_cnf",
        "stretch/negative",
        "stretch/stretch",
        "stretch/frame",
        "rv_strip",
        "energy/lower",
        "combinatorics/audit_lower",
        "energy/mizhaev_upper",
        "stretch/audit_mizhaev",
        "witness",
    ):
        run(script + ".py")
    run("combinatorics/arrangement.py", "--strip")
    if full:
        run("independent.py")
        run("energy/gap.py")
    run("combinatorics/audit_gap.py")
    # Also calls stretch/audit_gap.py before testing the stronger radius.
    run("stretch/gap_48.py")

    expected = json.loads(EXPECTED.read_bytes())
    for name, digest in expected.items():
        if fingerprint(work / name) != digest:
            raise ValueError(f"{name} differs from the recorded computation")
    if (work / "sample.csv").read_bytes() != (ROOT / "sample.csv").read_bytes():
        raise ValueError("CSV differs from the recorded sample")
    print(f"Verified {len(expected)} JSON results and sample.csv.")
    print("Both gluings: 4 positive and 20 negative defects, tetrahedral hull.")
    print("Infimum of E/(4 pi^2): Rost-Vigh 38/7, Mizhaev V2 in (87/16, 61/11].")


def main():
    if not __debug__:
        raise RuntimeError("The certificates require assertions. Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="also use SymPy and mpmath")
    parser.add_argument(
        "--out", type=Path, help="keep generated files in a NEW directory"
    )
    args = parser.parse_args()
    if args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        verify(args.out.resolve(), args.full)
    else:
        with tempfile.TemporaryDirectory(prefix="curvature9-") as name:
            verify(Path(name), args.full)


if __name__ == "__main__":
    main()
