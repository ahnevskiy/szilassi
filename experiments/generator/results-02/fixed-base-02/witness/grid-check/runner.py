"""Reproduce the exact C:15634 grid threshold. Only slot 63 is examined."""
from fractions import Fraction
from itertools import combinations
import json
import math
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
LAB = HERE.parent.parent
SRC = LAB.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(SRC))
from experiments.generator.base_shapes import lift, TEMPLATE
from experiments.generator.verify_search import check_sample
from experiments.hull.check import reconstruct
from experiments.surfaces.verify import verify


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_bytes())


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def det(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i * x * det([row[:i]+row[i+1:] for row in rows[1:]]) for i, x in enumerate(rows[0]))


def rank(rows):
    mat = [[Fraction(x) for x in row] for row in rows]
    n = 0
    for j in range(len(mat[0])):
        p = next((i for i in range(n, len(mat)) if mat[i][j]), None)
        if p is None:
            continue
        mat[n], mat[p] = mat[p], mat[n]
        for i in range(n+1, len(mat)):
            c = mat[i][j] / mat[n][j]
            mat[i] = [x-c*y for x, y in zip(mat[i], mat[n], strict=True)]
        n += 1
    return n


def sign(x):
    return int(x > 0) - int(x < 0)


def plane_rows(points, k, levels):
    return [[a, b, c, -d] for a, b, c, d in lift(points, k, levels)]


def linear_forms(points, case, match, triples):
    # Recover coefficients by evaluating each determinant on six unit
    # vectors. No cofactor formulas or optimization routines are imported.
    require(match["r"] == [-1] * 6 and match["u"] == 1, "unexpected base gauge")
    unit = [plane_rows(points, [int(i == j) for j in range(6)], 167) for i in range(6)]
    rows = []
    for four in combinations(range(1, 7), 4):
        target = case["q"]["".join(map(str, four))]
        rows.append([target * det([planes[i] for i in four]) for planes in unit])
    for idx, tri in enumerate(triples):
        if 0 not in tri:
            # Three side rows are reversed, so the sign flips.
            rows.append([-case["D"][idx] * det([planes[i][:3] for i in tri]) for planes in unit])
    require(len(rows) == 23 and all(any(r) for r in rows), "missing constraints")
    return [[x // math.gcd(*r) for x in r] for r in rows]


def verify_exclusion(case_id, forms, w):
    require(len(w) == 23 and min(w) >= 0 and max(w) > 0 and not any(w[15:]), "invalid weights")
    require(all(dot(w, col) == 0 for col in zip(*forms, strict=True)), "invalid certificate")
    support = [i for i, x in enumerate(w) if x]
    support_rank = rank([forms[i] for i in support])
    all_rank = rank(forms[:15])
    require(support_rank == all_rank == 3, "weak case not excluded")
    # Nonnegative signs force each supported row to zero. Their span
    # contains every side-plane quartet, forcing common intersection.
    return dict(caseID=case_id, support=support, weights=[w[i] for i in support],
                weightedSum=[dot(w, col) for col in zip(*forms, strict=True)],
                supportRank=support_rank, allQuartetsRank=all_rank)


def check_model(points, k, radius, case, triples, mirror=False):
    # The directed integer indices are independent of any common positive
    # step. Verify actual planes for the standard angular range [-12,12].
    step, levels = Fraction(12, radius), 2*radius+1
    planes = lift(points, k, levels)
    sample = dict(series="C", contour=points, tilts=k, planes=planes)
    check_sample(sample, 65, levels, step, TEMPLATE)
    model = reconstruct(sample, TEMPLATE)
    checks = verify(model, mode="strict")
    require(checks["strict"] and checks["genus"] == 1 and checks["pairCounts"] == {"1": 21}, "bad surface")
    # Also check the signs of ALL determinants and all vertex-plane
    # evaluations directly on the exact reconstructed model.
    physical = plane_rows(points, k, levels)
    h = -1 if mirror else 1
    r = [h] + [-1]*6
    for key, value in case["q"].items():
        ids = list(map(int, key))
        require(sign(det([physical[i] for i in ids])) == h*math.prod(r[i] for i in ids)*value,
                f"q[{key}] mismatch")
    for v, tri in enumerate(triples):
        require(sign(det([physical[i][:3] for i in tri])) == h*math.prod(r[i] for i in tri)*case["D"][v],
                f"normal determinant mismatch at {v}")
        xyz = [Fraction(t) for t in model["vertices"]["".join(map(str, tri))]] + [1]
        for f, row in enumerate(physical):
            require(sign(dot(row, xyz)) == r[f]*case["s"][v][f], f"side mismatch at {(v,f)}")
    summary = {k: checks[k] for k in ("strict", "V", "E", "F", "chi", "genus", "pairCounts", "volume")}
    return dict(N=radius, levels=levels, step=str(step), tilts=k, planes=planes, geometry=summary), model


def main():
    atlas = load(LAB / "sign-audit" / "cases.json")
    cases = {c["id"]: c for c in atlas["cases"]}
    triples = atlas["triples"]
    base = load(LAB / "bases.json")[63]
    audit = load(LAB / "sign-audit" / "audit.json")["rows"][63]
    obs = load(HERE.parent / "witnesses.json")["rows"][63]
    require(all(b["slot"] == 63 and b["origin"] == 15634 for b in (base, audit, obs)), "wrong base")
    require([c["match"] for c in obs["certificates"]] == audit["matches"], "case list differs")
    require([m["id"] for m in audit["matches"]] == [1, 2, 9] and not audit["zeroQ"], "wrong cases")
    q = base["contour"]
    excluded, forms = [], {}
    for c in obs["certificates"]:
        i = c["match"]["id"]
        forms[i] = linear_forms(q, cases[i], c["match"], triples)
        if i != 2:
            excluded.append(verify_exclusion(i, forms[i], c["weights"]))
    selected = [2, 14, 18, 19]
    require([forms[2][i] for i in selected] == [
        [-23040,58448,-75308,0,0,1407], [0,0,156,-2496,2664,-259],
        [5,0,0,3,2,0], [0,-22,28,0,-9,0]], "four rows differ from Go")
    # Certify the boundary directly on adjacent nested boxes. Negative
    # arguments are an instruction to scan the relaxed A,B >= 0 version.
    args = [60, -60, 82, -82, 83, -83, 128]
    scans = json.loads(subprocess.check_output(["go", "run", str(HERE / "check.go"), *map(str, args)], cwd=HERE))
    verified = []
    for arg, row in zip(args, scans, strict=True):
        N, weak = abs(arg), arg < 0
        require(row["N"] == N and row["relaxedAB"] == weak and row["triples"] == (2*N+1)**3, "bad box")
        k = row["maximizer"]
        values = [dot(a, k) for a in forms[2]]
        require(max(map(abs, k)) <= N and row["ABCD"] == [values[i] for i in selected], "bad maximizer")
        require(min(values[18], values[19]) > 0 and values[2] >= int(not weak), "bad constraints")
        if N <= 82:
            require(row["feasibleTriples"] == 0 and values[14] < int(not weak), "lower bound failed")
            continue
        require(min(values) > 0 and row["feasibleTriples"] > 0, "maximizer failed another sign")
        if N == 83:
            require(row["feasibleTriples"] == 1 and values[14] < 259, "uniqueness not established")
        if not weak:
            proof, model = check_model(q, k, N, cases[2], triples)
            proof["rowValues"] = values
            proof["mirrorVerified"] = check_model(q, [-x for x in k], N, cases[2], triples, mirror=True)[0]["geometry"]["strict"]
            verified.append(proof)
            if N == 83:
                require(model == load(HERE / "model-83.json"), "archived model differs")
    archived = load(HERE / "report.json")
    for key in ("goVersion", "sha256"):
        archived.pop(key)
    expected = dict(slot=63, origin=15634, contour=q, minimumN=83, minimumLevels=167,
                    exclusions=excluded, caseID=2, rowIndices=selected, primitiveRows=forms[2],
                    scans=scans, verified=verified)
    require(expected == archived, "threshold report differs")
    for row in scans:
        print(f"N={row['N']:3} relaxedAB={int(row['relaxedAB'])} triples={row['triples']} "
              f"maxB={row['maxB']} feasibleTriples={row['feasibleTriples']}")
    print("minimum N=83, k =", verified[0]["tilts"], "and its reflection. Strict embeddings verified.")


if __name__ == "__main__":
    main()
