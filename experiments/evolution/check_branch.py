"""Repeat the finite checks behind branch 08, including the slow covers.

Run python -B -m experiments.evolution.check_branch from the repository root.
This runs the verifiers in fresh processes. No search or data files are updated.
The analytic arguments in the notes still need mathematical review.
"""

import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
STRICT = HERE.parent / "strict7"
PYTHON = (sys.executable, "-B")
MODULES = (
    "concentration",
    "flat",
    "short_edges",
    "check_limits",
    "check_angles",
    "check_contacts",
    "check_coincidences",
    "projective",
    "local_peak",
    "curve",
    "check_slices",
    "exclude_dr",
    "slices_bound",
    "check_orders",
    "check_candidates",
    "screen_d",
    "boundary_d",
    "check_flat_orders",
    "global_bound",
    "check_transfer",
    "check_fixed_orders",
    "separation",
    "check_near",
    "check_middle",
    "check_area",
)


def run(*cmd, cwd=ROOT, capture=False):
    """Stop at the first failed command, keeping its output available."""
    print("+", *cmd, flush=True)
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    process = subprocess.run(
        cmd,
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE if capture else None,
        check=False,
    )
    if process.returncode:
        if capture:
            sys.stderr.buffer.write(process.stdout)
        process.check_returncode()
    return process.stdout


def main():
    if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
        raise RuntimeError("Enable assertions in the parent and child processes.")
    start = time.monotonic()
    go = run(
        "go",
        "test",
        "-count=1",
        "-v",
        "-run",
        "TestFaceCycles|TestDeformation|TestCurvature",
        "./cmd/szilassi",
        capture=True,
    )
    print(go.decode("utf8"), end="")
    for name in (
        b"TestCurvatureCanonicalSides",
        b"TestCurvatureSigns",
        b"TestCurvatureReference",
    ):
        if b"--- PASS: " + name + b" " not in go:
            raise RuntimeError(f"Go test did not run: {name!r}")
    for script in ("verify.py", "audit.py", "reference.py"):
        run(*PYTHON, script, cwd=STRICT)
    run(*PYTHON, "-m", "unittest", "discover", "-v", cwd=STRICT)
    run(
        "node",
        "--test",
        "cmd/szilassi/lab.test.js",
        "experiments/evolution/evolution.test.js",
    )
    replay = run("node", "experiments/evolution/run.js", capture=True)
    if json.loads(replay) != json.loads((HERE / "results.json").read_bytes()):
        raise RuntimeError("The evolution replay differs from results.json")
    tests = sorted("experiments.evolution." + p.stem for p in HERE.glob("test_*.py"))
    if not tests:
        raise RuntimeError("Missing tests for branch 08")
    run(*PYTHON, "-m", "unittest", "-v", *tests)
    # This verifies the export only. It never invokes a solver.
    query = run(
        *PYTHON, "-m", "experiments.evolution.decision", "488/489", capture=True
    )
    if query.count(b"(declare-fun") != 270 or query.count(b"(check-sat)") != 1:
        raise RuntimeError("Unexpected polynomial query")
    for name in MODULES:
        run(*PYTHON, "-m", "experiments.evolution." + name)
    print(f"Branch 08 finite checks passed in {time.monotonic() - start:.1f} s.")


if __name__ == "__main__":
    main()
