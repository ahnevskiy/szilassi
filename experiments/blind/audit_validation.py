"""Compare full and validation-only checks on the archived controls.

Run from the repository root with --data pointing to trace_pipeline output.
An optional --base directory can supply the original experiments/ sources.
"""
import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import importlib
from itertools import zip_longest
import json
from pathlib import Path
import platform
import sys


class Audit:
    def __init__(self, data, out, base):
        self.data = data
        self.out = out
        self.base = base
        self.repo = Path(__file__).resolve().parents[2]
        reference = Path(__file__).with_name("pipeline-audit") / "validation.json"
        previous = json.loads(reference.read_bytes())
        self.manifest = {c["name"]: c["sha256"] for c in previous["controls"]}
        self.baseline = previous["baseline"]

    def save(self, name, obj):
        with (self.out / name).open("x", encoding="utf-8") as output:
            json.dump(obj, output, ensure_ascii=False, indent=2)
            output.write("\n")

    def fail(self, case, trial, baseline, candidate, raw=None):
        doc = dict(case=case, firstTrial=trial, baseline=baseline, validationOnly=candidate, input=raw)
        self.save("validation-mismatch.json", doc)
        raise RuntimeError(f"Mismatch at {case}, trial {trial}")

    def load(self, root):
        # Load both modules together; the blind verifier imports its own surface code.
        saved = {}
        for name in list(sys.modules):
            if name == "experiments" or name.startswith("experiments."):
                saved[name] = sys.modules.pop(name)
        sys.path.insert(0, str(root))
        try:
            blind = importlib.import_module("experiments.blind.verify")
            surfaces = importlib.import_module("experiments.surfaces.verify")
            paths = {}
            for module in (blind, surfaces):
                path = Path(module.__file__).resolve()
                rel = path.relative_to(root).as_posix()
                paths[rel] = sha(path.read_bytes())
                if root == self.base and paths[rel] != self.baseline[rel]:
                    raise RuntimeError(f"Baseline drift {rel}")
            if blind.verify is not surfaces.verify:
                raise RuntimeError("Crossed source trees")
            return blind, paths
        finally:
            sys.path.pop(0)
            for name in list(sys.modules):
                if name == "experiments" or name.startswith("experiments."):
                    del sys.modules[name]
            sys.modules.update(saved)

    def run(self):
        self.out.mkdir(parents=True, exist_ok=False)
        ref, rh = self.load(self.base or self.repo)
        new, nh = self.load(self.repo)
        result = dict(python=platform.python_version(), auditSHA256=sha(Path(__file__).read_bytes()),
                      baseline=rh, candidate=nh, controls=[], models=0, trialsInReports=0,
                      compared=["ordered trial", "regenerated planes", "ordered cycles", "genus", "incidence",
                                "undirected edges by face", "summary"], mutations=[], mismatches=0)
        names = [f"data/7-{875900001+500000*i}.json" for i in range(6)] + ["data/8-10001.json"]
        hist = Counter()
        for name in names:
            raw = (self.data / Path(name).name).read_bytes()
            if sha(raw) != self.manifest[name]:
                raise RuntimeError(f"Archived report changed {name}")
            supplied = json.loads(raw)
            a, x = inspect(raw, ref, False)
            b, y = inspect(raw, new, True)
            for u, v in zip_longest(x, y):
                if encode(u) != encode(v):
                    self.fail(name, (u or v)["trial"], u, v)
            if "error" in a or a != b:
                cursor = min(len(x), len(y))
                hit = supplied["hits"][cursor] if cursor < len(supplied["hits"]) else {}
                self.fail(name, hit.get("trial"), a, b, hit)
            result["controls"].append(dict(name=name, sha256=sha(raw), counts=supplied["counts"], summary=a,
                                           orderedModelSHA256=sha(encode(x)), candidateModelSHA256=sha(encode(y))))
            hist.update(a["byGenus"])
            result["models"] += len(x)
            result["trialsInReports"] += a["trials"]
        if result["models"] != 1120 or result["trialsInReports"] != 3050000:
            self.fail("coverage", None, [1120, 3050000], [result["models"], result["trialsInReports"]])
        first = (self.data / Path(names[0]).name).read_bytes()
        for case, d in corruptions(json.loads(first)):
            raw = encode(d)
            a, x = inspect(raw, ref, False)
            b, y = inspect(raw, new, True)
            if a.get("error") not in {"Invalid", "ValueError"} or a != b or encode(x) != encode(y):
                self.fail(case, d["hits"][min(len(x), len(y), len(d["hits"])-1)]["trial"], [a, x], [b, y], d)
            result["mutations"].append(dict(name=case, inputSHA256=sha(raw), rejection=a))
        result.update(byGenus=dict(hist), rejectedMutations=len(result["mutations"]))
        self.save("validation.json", result)
        print(result["models"], result["byGenus"], result["rejectedMutations"], result["mismatches"])


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def inspect(raw, mod, short):
    # Wrap a single call to check. Record the actual genus, incidence and
    # undirected edge keys produced for each hit in order, even within a trial.
    report = json.loads(raw, object_pairs_hook=mod.unique)
    original, verifier = mod.check_faces, mod.verify
    models, incidence = [], []

    def surface(*a, **kw):
        ans = verifier(*a, **kw)
        if short and set(ans) != {"genus", "incidence"}:
            raise AssertionError("short path was not taken")
        incidence.append(ans["incidence"])
        return ans

    def faces(*a, **kw):
        hit = report["hits"][len(models)]
        genus, edges = original(*a, **kw)
        if a[0] is not hit["faces"]:
            raise AssertionError("unexpected hit order")
        planes = mod.draw_planes(report["seed"], hit["trial"], report["faces"], report["bound"])
        if encode(planes) != encode(hit["planes"]):
            raise AssertionError("replay mismatch")
        models.append(dict(trial=hit["trial"], planes=planes, faces=hit["faces"], genus=genus,
                           incidence=incidence[-1], key=[sorted(group) for group in edges]))
        return genus, edges

    mod.verify, mod.check_faces = surface, faces
    try:
        summary = mod.check(report, **({"validation_only": True} if short else {}))
        if not len(report["hits"]) == len(models) == len(incidence) == summary["verifiedHits"]:
            raise AssertionError("incomplete verification")
        return summary, models
    except Exception as e:
        return {"error": type(e).__name__, "message": str(e)}, models
    finally:
        mod.check_faces, mod.verify = original, verifier


def corruptions(template):
    # Restrict corruptions to two known successes so every control is cheap.
    source = deepcopy(template)
    source["hits"] = source["hits"][:2]
    source["counts"]["found"] = 2
    source["counts"]["empty"] = source["trials"] - source["counts"]["degenerate"] - 2
    for kind in ("wrongSeed", "badCoefficient", "boolCoefficient", "missingFace", "repeatVertex",
                 "nonincidentTriple", "shortFace", "duplicateModel", "unordered", "wrongGenus",
                 "badCount", "badTrial", "badVersion", "missingHit", "swappedVertices"):
        mutated = deepcopy(source)
        hit = mutated["hits"][0]
        if kind == "wrongSeed":
            mutated["seed"] += 1
        if kind == "badCoefficient":
            hit["planes"][0][3] += 1
        if kind == "boolCoefficient":
            hit["planes"][0][0] = False
        if kind == "missingFace":
            del hit["faces"]["0"]
        if kind == "repeatVertex":
            hit["faces"]["0"][1] = hit["faces"]["0"][0]
        if kind == "nonincidentTriple":
            hit["faces"]["0"][0] = "123"
        if kind == "shortFace":
            del hit["faces"]["0"][2:]
        if kind == "duplicateModel":
            duplicate = deepcopy(hit)
            duplicate["faces"]["0"].reverse()
            mutated["hits"].insert(1, duplicate)
        if kind == "unordered":
            mutated["hits"].reverse()
        if kind == "wrongGenus":
            mutated["genus"] = 2
        if kind == "badCount":
            mutated["counts"]["empty"] += 1
        if kind == "badTrial":
            hit["trial"] = source["start"] - 1
        if kind == "badVersion":
            mutated["algorithm"] = "broken"
        if kind == "missingHit":
            mutated["hits"].pop()
        if kind == "swappedVertices":
            f = hit["faces"]["0"]
            f[1], f[2] = f[2], f[1]
        yield kind, mutated


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--base", type=Path)
    args = parser.parse_args()
    Audit(args.data, args.out, args.base.resolve() if args.base else None).run()
