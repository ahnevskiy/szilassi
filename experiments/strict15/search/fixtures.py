"""Write the pinned input, test signs against exact coordinates, then allow runs."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from experiments.strict15 import audit, coordinates


def save(path, data):
    raw = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode()+b"\n"
    if path.exists():
        audit.require(raw == path.read_bytes(), str(path) + " changed")
    else:
        path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()


def controls():
    models = json.loads((audit.MODELS.parent/"certificates.json").read_bytes())
    for name in ("tetrahedron", "szilassi"):
        n, word, _ = audit.model_words(name)
        original = [row for _,row in sorted(models[name]["planes"].items())]
        base = [[2000*v+pow(i+2,k,17) for k,v in enumerate(row)]
                for i,row in enumerate(original)]
        yield dict(scheme=name, n=n, word=word, planes=original)
        yield dict(scheme=name, n=n, word=word, planes=base)
        if name == "szilassi":
            for i in range(7):
                for k in range(4):
                    for step in (-12, -6, -3, -2, -1, 1, 2, 3, 6, 12):
                        changed = [r[:] for r in base]
                        changed[i][k] += 1000*step
                        if abs(changed[i][k]) <= 16000:
                            yield dict(scheme=name, n=n, word=word, planes=changed)


def run(program, root):
    root.mkdir(exist_ok=True, parents=True)
    samples = list(controls())
    src = root/"controls.json"
    hc = save(src, samples)
    cmd = [str(program.resolve()), "-mode", "score", "-in", str(src)]
    out = subprocess.check_output(cmd)
    audit.require(out == subprocess.check_output(cmd+["-workers","3"]), "control replay")
    observed = [json.loads(line) for line in out.splitlines()]
    stats = dict(count=len(samples), singular=0, strict=0, crossing=0, tested=0, bad=0)
    diagnostics = []
    for no, (case,row) in enumerate(zip(samples, observed, strict=True)):
        check = coordinates.check(case)
        audit.require(case["planes"]==row["planes"] and case["scheme"]==row["scheme"], "row order")
        if no < 4:
            audit.require(check["strict"], "known surface failed")
        if row["invalid"]:
            audit.require(not check["generalPosition"] and no >= 4, "unexpected degeneracy")
            stats["singular"] += 1
        else:
            audit.require((row["crossings"],row["simple"],row["perFace"]) ==
                          (check["crossings"],check["simple"],check["perFace"]), f"disagreement {no}")
            stats["tested"] += 1
            stats["strict"] += check["strict"]
            stats["crossing"] += check["crossings"]>0
            stats["bad"] += check["contacts"]["bad"]
        diagnostics.append(dict(search=row,exact=check))
    audit.require(stats["crossing"]>0 and stats["bad"]>0, "missing negative control")
    h = save(root/"checks.json", diagnostics)
    catalog = [dict(n=15,scheme=i,word=w) for i,w in enumerate(audit.inputs()["maps"],1)]
    for row in catalog:
        audit.reconstruct(row["n"],row["word"])
    hs = save(root/"cases.json",catalog)
    print(json.dumps(dict(program=hashlib.sha256(program.read_bytes()).hexdigest(),
                          controls=hc, checks=h, cases=hs, stats=stats)))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program",type=Path)
    parser.add_argument("out",type=Path)
    args=parser.parse_args()
    run(args.program,args.out)
