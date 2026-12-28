"""Replay each distinct selected Go trajectory and compare exact geometry."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
EVIDENCE = HERE.parent / "evidence"
sys.path.insert(0, str(ROOT))

from experiments.strict15 import audit, coordinates


def read(name):
    return json.loads((EVIDENCE/name).read_bytes(), object_pairs_hook=audit.unique)


def main():
    selection = read("selection.json")
    runs = {r["label"]: r for r in read("summary.json")["series"]}
    checked = {}
    groups = sys.argv[1:] or list(selection)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/("planes.exe" if os.name == "nt" else "planes")
        subprocess.run(["go", "build", "-o", str(exe), "./experiments/strict15/search"],
                       cwd=ROOT, check=True)
        for group in groups:
            for target in selection[group]:
                ref = tuple(target["ref"])
                if ref in checked:
                    audit.require(target == checked[ref], "different results at same ref")
                    continue
                panel, scheme, attempt, step = ref
                run = runs[panel]
                audit.require(run["first"] <= attempt < run["first"] + run["count"],
                              "trajectory outside panel")
                origin = {"b": "a", "c": "a", "o": "l", "r": "p"}.get(panel[0], panel[0])
                raw = (EVIDENCE/"inputs"/(origin+".json")).read_bytes().replace(b"\r\n", b"\n")
                audit.require(hashlib.sha256(raw).hexdigest() == run["source"], "input hash")
                rows = [r for r in json.loads(raw) if r["scheme"] == scheme]
                audit.require(len(rows) == 1 and rows[0]["word"] == list(audit.inputs()["maps"])[scheme-1],
                              "wrong gluing")
                path = Path(tmp)/"input.json"
                path.write_bytes(json.dumps(rows).encode())
                cmd = [str(exe), "-mode", run["mode"], "-in", str(path),
                       "-workers", "1", "-seed", str(run["seed"]), "-first", str(attempt),
                       "-count", "1", "-steps", str(run["steps"])]
                result = json.loads(subprocess.check_output(cmd))
                audit.require(result["planes"] == target["planes"] and result["bestAt"] == step
                              and result["attempt"] == attempt and result["scheme"] == scheme
                              and result["mode"] == run["mode"] and result["seed"] == run["seed"],
                              f"trajectory mismatch at {ref}")
                check = coordinates.check(result)
                audit.require(check["perFace"] == result["perFace"]
                              and check["crossings"] == target["crossings"] == result["crossings"]
                              and check["simple"] == target["simple"] == result["simple"]
                              and check["contacts"]["proper"] == target["proper"]
                              and check["contacts"]["bad"] == target["bad"]
                              and check["strict"] == target["strict"], f"geometry mismatch at {ref}")
                checked[ref] = target
                print(*ref, "OK", flush=True)
    print("Distinct trajectories reproduced:", len(checked))


if __name__ == "__main__":
    main()
