"""Run from the Szilassi repository root. Re-enumerate the atlas and compare with the published data."""

from collections import Counter
import hashlib
from itertools import combinations, product
import json
import os
from pathlib import Path
import subprocess
import tempfile


HERE = Path(__file__).resolve().parent
BASES = HERE.parent / "bases.json"
PACKAGE = Path.cwd() / "cmd" / "szilassi"
QUARTETS = ["".join(map(str, q)) for q in combinations(range(7), 4)]
BASE_Q = [k for k in QUARTETS if k.startswith("0")]
SIGNS = (-1, 1)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def export():
    virtual = PACKAGE / "algebraic_sign_audit_test.go"
    if virtual.exists() or not (PACKAGE / "curvature_test.go").is_file():
        raise RuntimeError("run from repo root without a conflicting overlay")
    with tempfile.TemporaryDirectory(prefix="szilassi-sign-audit-") as tmp:
        overlay = Path(tmp) / "overlay.json"
        overlay.write_text(json.dumps({"Replace": {str(virtual): str(HERE / "sign_test.go.txt")}}), encoding="utf-8")
        env = dict(os.environ, SZILASSI_SIGN_AUDIT=tmp, SZILASSI_SIGN_BASES=str(BASES))
        subprocess.run(["go", "test", "-vet=off", "-count=1", "-overlay", str(overlay),
                        "-v", "-run", "^TestExportFixedSignAtlas$", "./cmd/szilassi"], env=env, check=True)
        data = (Path(tmp) / "cases.json").read_bytes()
        check(json.loads(data) == json.loads((HERE / "cases.json").read_bytes()), "sign atlas mismatch")
        return json.loads(data), json.loads((Path(tmp) / "reference.json").read_bytes())


def check(ok, why):
    if not ok:
        raise ValueError(why)


def sign(x):
    return int(x > 0) - int(x < 0)


def det3(p, q, r):
    a, b, c = p
    d, e, f = q
    g, h, k = r
    return a * (e * k - f * h) - b * (d * k - f * g) + c * (d * h - e * g)


def read_planar_signs(points, triples):
    # The scale 6 in lift is positive. Along z=0 the last three rows
    # reduce to these 2D homogeneous lines after deleting column z.
    lines = [(0, 0, 0)]
    check(sum(points[i-1][0] * y - points[i-1][1] * x for i, (x, y) in enumerate(points)) > 0,
          "expected CCW orientation")
    for j, (x, y) in enumerate(points):
        px, py = points[j - 1]
        a, b = y - py, px - x
        lines.append((a, b, -a * x - b * y))
    q = {key: sign(det3(*(lines[int(t)] for t in key[1:]))) for key in BASE_Q}
    s = [[sign(a * x + b * y + c) for a, b, c in lines] for x, y in points]
    d = []
    for v, (z, i, j) in enumerate(triples[:6]):
        check(z == 0 and s[v][i] == s[v][j] == 0, "incidence mismatch")
        a, b, _ = lines[i]
        e, f, _ = lines[j]
        d.append(sign(a * f - b * e))
    check(0 not in d, "consecutive edges are collinear")
    return {"q": q, "s": s, "D": d}


def verify_sign_table(table, triples):
    for v, d in enumerate(table["D"]):
        for f, side in enumerate(table["s"][v]):
            if f in triples[v]:
                check(side == 0, "nonzero incidence")
                continue
            key = "".join(map(str, sorted([*triples[v], f])))
            parity = (-1) ** sum(t > f for t in triples[v])
            check(side == d * parity * table["q"][key], f"unexpected sign at {v=}, {f=}")


def orientations():
    for r in product(SIGNS, repeat=6):
        flips = {key: r[int(key[1])-1] * r[int(key[2])-1] * r[int(key[3])-1] for key in BASE_Q}
        for u in SIGNS:
            yield r, u, {key: u * p for key, p in flips.items()}


def compatible(obs, cases, flips, triples):
    # All 2^7 orientation assignments are tested. The only omitted entries
    # are zeros of the actual base, which impose no sign restriction.
    known_q = [(key, v) for key, v in obs["q"].items() if v]
    known_s = [(v, f, side) for v, row in enumerate(obs["s"]) for f, side in enumerate(row) if side]
    matches, q_only, s_only = [], set(), set()
    for c in cases:
        for r, u, multipliers in flips:
            q_ok = all(c["q"][key] * multipliers[key] == v for key, v in known_q)
            s_ok = all(c["s"][v][f] * r[f-1] == side for v, f, side in known_s)
            if q_ok:
                q_only.add(c["id"])
            if s_ok:
                s_only.add(c["id"])
            if q_ok and s_ok:
                # The six adjacent-pair normal minors are redundant for a
                # simple noncollinear hexagon. Audit them independently.
                for v, (_, i, j) in enumerate(triples[:6]):
                    check(obs["D"][v] == c["D"][v] * u * r[i-1] * r[j-1], "D mismatch")
                matches.append({"id": c["id"], "r": r, "u": u})
    return matches, sorted(q_only), sorted(s_only)


def summary(rows):
    return {
        "total": len(rows),
        "qAlone": sum(bool(r["qAlone"]) for r in rows),
        "sAlone": sum(bool(r["sAlone"]) for r in rows),
        "compatible": sum(bool(r["matches"]) for r in rows),
        "incompatible": sum(not r["matches"] for r in rows),
        "zeroRows": sum(bool(r["zeroQ"] or r["zeroS"]) for r in rows),
        "compatibleWithZeros": sum(bool(r["matches"]) and bool(r["zeroQ"] or r["zeroS"]) for r in rows),
        "multiplicity": dict(sorted(Counter(len(r["matches"]) for r in rows).items())),
        "slots": [r["slot"] for r in rows if r["matches"]],
    }


def main():
    before = sha(BASES)
    atlas, reference = export()
    cases, triples = atlas["cases"], atlas["triples"]
    for c in cases:
        check(sorted(c["q"]) == QUARTETS and all(x in SIGNS for x in c["q"].values()), "bad q")
        check(c["D"][0] == 1 and sum(c["roles"]) == c["R"] == 8, "changed gauge or role count")
        verify_sign_table(c, triples)
    flips = list(orientations())
    check(len(flips) == 128, "incomplete orientation coverage")
    rows = []
    for b, go_ref in zip(json.loads(BASES.read_bytes()), reference, strict=True):
        obs = read_planar_signs(b["contour"], triples)
        check(obs == go_ref, f"planar determinants differ from homogeneous ones at slot {b['slot']}")
        verify_sign_table(obs, triples)
        matches, q_ok, s_ok = compatible(obs, cases, flips, triples)
        check(all(cases[m["id"] - 1]["roles"][0] == b["cuts"] for m in matches), "inconsistent role")
        zero_q = [k for k, v in obs["q"].items() if not v]
        zero_s = [[v, f] for v, row in enumerate(obs["s"]) for f, side in enumerate(row)
                  if not side and f not in triples[v]]
        rows.append({"slot": b["slot"], "origin": b["origin"], "cuts": b["cuts"], **obs,
                     "matches": matches, "zeroQ": zero_q, "zeroS": zero_s, "qAlone": q_ok, "sAlone": s_ok})
    check(len(rows) == 300 and sha(BASES) == before, "changed inputs")
    stats = [summary([r for r in rows if r["cuts"] == i]) for i in range(3)]
    report = {
        "basesSHA256": before, "casesSHA256": sha(HERE / "cases.json"),
        "sourcesSHA256": {p.name: sha(p) for p in (PACKAGE / "curvature_test.go", PACKAGE / "geometry.go",
                                                    PACKAGE / "experiment.go", HERE / "sign_test.go.txt", Path(__file__))},
        "conventions": {
            "row": "q, s and D are actual planar signs. See cases.json for the gauge of the enumerated cases.",
            "matches": "Case id and shared sign choices r=[r1,...,r6], u. All 128 choices tested for each of the 21 cases per input. No cyclic shift or relabelling.",
            "zeros": "Ignore each zero among actual q[0ijk] and nonincident actual s[v][f]. Keep all other constraints, jointly. These are conservative necessary conditions only.",
            "byCuts": "Index equals number of reflex turns of face 0. No condition on that role is used to select matches.",
        },
        "byCuts": stats, "overall": summary(rows), "rows": rows,
    }
    archived = json.loads((HERE / "audit.json").read_bytes())
    # The archival source checksums describe the development snapshot.
    for obj in (archived, report):
        obj.pop("sourcesSHA256")
    check(json.loads(json.dumps(report)) == archived, "planar audit mismatch")
    print("Reproduced 21 sign cases and the planar audit of 300 bases.")
    for i, group in enumerate(stats):
        print(i, {k: v for k, v in group.items() if k != "slots"})


if __name__ == "__main__":
    main()
