"""Independent exact certificate check. Run with python -B -X utf8 check.py.

Read only the fixed-base-02 experiment, the repository geometry sources and
the two sign-audit tables. Recompute forms from full determinants, never
call the solver. The 21 sign cases are inputs, not re-enumerated here.
"""
import sys
sys.dont_write_bytecode = True

import gzip
import hashlib
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SRC = ROOT.parents[3]
if not __debug__:
    raise RuntimeError("Run without -O so all certificate checks are active")


def content(path):
    if path == ROOT / "results.json":
        return gzip.decompress((ROOT / "results.json.gz").read_bytes())
    return path.read_bytes()


def sha(p):
    return hashlib.sha256(content(p)).hexdigest()


def read(p):
    return json.loads(content(p))


def name(items):
    return "".join(map(str, items))


def sign(x):
    return int(x > 0) - int(x < 0)


def parity(items):
    return (-1)**sum(a > b for a, b in combinations(items, 2))


TERMS = {n: [(parity(p), p) for p in permutations(range(n))] for n in (3, 4)}
ALL = tuple(combinations(range(7), 4))
SIDE = tuple(it for it in ALL if 0 not in it)
UNITS = [[int(i == j) for j in range(6)] for i in range(6)]


def det(planes, labels):
    # For 3 labels take the normal matrix. For 4 take full rows (a,b,c,-d).
    matrix = [planes[i] for i in labels]
    return sum(s * prod(row[j] for row, j in zip(matrix, p))
               for s, p in TERMS[len(labels)])


def lift(points, k):
    planes = [(0, 0, 1, 0)]
    for i, (x, y) in enumerate(points):
        u, v = points[i-1]
        a, b = y-v, u-x
        planes.append((30*a, 30*b, max(abs(a), abs(b))*k[i], -30*(a*x+b*y)))
    return planes


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def vector(x, n):
    return isinstance(x, list) and len(x) == n and all(type(a) is int for a in x)


def audit_cases(table, template):
    triples = [tuple(t) for t in table["triples"]]
    assert set(map(name, triples)) == set(template["vertices"])
    assert [name(t) for t in triples[:6]] == template["faces"]["0"]
    for i, cycle in enumerate(table["faceCycles"]):
        assert [name(triples[j]) for j in cycle] == template["faces"][str(i)]
    assert len(triples) == 14 and len(table["cases"]) == 21
    for idx, case in enumerate(table["cases"], 1):
        assert case["id"] == idx and case["R"] == 8
        assert set(case["q"]) == set(map(name, ALL))
        assert set(case["q"].values()) <= {-1, 1}
        assert len(case["D"]) == 14 and set(case["D"]) <= {-1, 1}
        for v, t in enumerate(triples):
            assert list(t) == sorted(t)
            for i in range(7):
                labels = t + (i,)
                s = 0 if i in t else (parity(labels) * case["q"][name(sorted(labels))]
                                      * case["D"][v])
                assert case["s"][v][i] == s
    # Every external test names a 4-set. At least one such test per
    # 4-set suffices for fourth_plane to enforce all nonzero brackets.
    covered = {name(f): [name(t) for t in triples if set(t) <= set(f)] for f in ALL}
    assert all(covered.values()) and sum(map(len, covered.values())) == 56
    return triples, covered


def planar(points, audit, cases, triples):
    # Recover all 6 row signs from their nonzero planar incidences. Each
    # row has a nonzero evaluation on every data record, so there is no
    # remaining sign choice. Then u follows from D[0]. Ignore zeros in
    # nonincident planar signs just as in the original conservative audit.
    planes = lift(points, [0]*6)
    q = {name(f): sign(det(planes, f)) for f in ALL if 0 in f}
    s = [[sign(dot(p, (x, y, 0, 1))) for p in planes] for x, y in points]
    d = [sign(det(planes, t)) for t in triples[:6]]
    assert all(d) and (q, s, d) == (audit["q"], audit["s"], audit["D"])
    assert all(any(row[i] for row in s) for i in range(1, 7))
    matches = []
    for case in cases:
        r = [1]
        for i in range(1, 7):
            choices = {row[i]*case["s"][v][i] for v, row in enumerate(s) if row[i]}
            if len(choices) != 1 or 0 in choices:
                break
            r.append(choices.pop())
        if len(r) < 7:
            continue
        u = d[0] * case["D"][0] * prod(r[i] for i in triples[0])
        if any(value and value != u*case["q"][key]*prod(r[int(i)] for i in key)
               for key, value in q.items()):
            continue
        assert all(d[v] == u*case["D"][v]*prod(r[i] for i in t)
                   for v, t in enumerate(triples[:6]))
        matches.append({"id": case["id"], "r": r[1:], "u": u})
    assert matches == audit["matches"]
    return matches, not all(q.values())


def system(points, triples, match, case):
    # In the gauge r0=+1 the common orientation is u. Reversing all
    # tilts realizes the other gauge. There is only one c column, so
    # a determinant on side planes is linear in k, with no free term.
    r = [1] + match["r"]
    matrices = [lift(points, k) for k in UNITS]
    forms = []
    for f in SIDE + tuple(triples[6:]):
        orientation = match["u"] * prod(r[i] for i in f)
        expected = case["q"][name(f)] if len(f) == 4 else case["D"][triples.index(f)]
        coeffs = [orientation * expected * det(mat, f) for mat in matrices]
        g = gcd(*coeffs)
        assert g > 0
        forms.append([x // g for x in coeffs])
    assert len(forms) == 23
    return forms


def exact_geometry(points, k, template, grid):
    planes = lift(points, k)
    sample = dict(series="C", contour=points, tilts=k,
                  planes=[[a,b,c,-d] for a,b,c,d in planes])
    if grid:
        assert max(map(abs, k)) <= 60
        check_sample(sample, 65, 121, Fraction(1, 5), template)
    model = reconstruct(sample, template)
    for vertex, point in zip(template["faces"]["0"], points, strict=True):
        assert list(map(Fraction, model["vertices"][vertex])) == [*point, 0]
    assert len(model["vertices"]) == 14
    report = verify(model, mode="strict")
    assert report["strict"] and report["genus"] == 1 and report["pairCounts"] == {"1": 21}
    assert all(det(planes, f) for f in ALL)


def check():
    inputs = ["bases.json", "results.json", "sign-audit/cases.json",
              "sign-audit/audit.json", "witness/witnesses.json"]
    files = {path: sha(ROOT/path) for path in inputs}
    bases, results, table, audit, witnesses = [read(ROOT/p) for p in inputs]
    for path in inputs[:4]:
        assert files[path] == witnesses["sha256"]["../"+path]
    assert files["bases.json"] == audit["basesSHA256"] == results["basesSHA256"]
    assert files["sign-audit/cases.json"] == audit["casesSHA256"]
    assert results["verified"] == 300000000 and results["differences"] == 0
    assert results["seed"] == 2026122705 and results["drawsPerBase"] == 1000000
    sys.path.insert(0, str(SRC))
    global check_sample, reconstruct, verify
    from experiments.generator.verify_search import check_sample
    from experiments.hull.check import reconstruct
    from experiments.surfaces.verify import verify
    for f in (check_sample, reconstruct, verify):
        assert Path(f.__code__.co_filename).resolve().is_relative_to(SRC)
    template = read(SRC/"experiments/surfaces/models/szilassi.json")
    triples, covered = audit_cases(table, template)
    rows = zip(bases, results["rows"], audit["rows"], witnesses["rows"], strict=True)
    stats, counts, classes = Counter(), Counter(), Counter()
    controls, new, multiple, zero_slots = [], [], [], []
    for slot, (base, results_row, audit_row, witness) in enumerate(rows):
        assert slot == base["slot"]
        for row in [results_row, audit_row, witness]:
            assert all(row[field] == base[field] for field in ("slot", "origin", "cuts"))
        points = base["contour"]
        matches, zeros = planar(points, audit_row, table["cases"], triples)
        if zeros:
            assert not matches
            zero_slots.append(slot)
        certs = witness["certificates"]
        assert [c["match"] for c in certs] == matches
        counts["systems"] += len(certs)
        feasible, grid_ids = [], []
        for cert in certs:
            match = cert["match"]
            case_id = match["id"]
            forms = system(points, triples, match, table["cases"][case_id-1])
            if "weights" in cert:
                assert set(cert) == {"match", "weights"}
                w = cert["weights"]
                assert vector(w, 23) and min(w) >= 0 and max(w) > 0
                assert all(dot(w, col) == 0 for col in zip(*forms)), (slot, case_id)
                stats["infeasible"] += 1
                continue
            assert set(cert) in ({"match", "direction"}, {"match", "direction", "grid"})
            for field in ("direction", "grid"):
                if field not in cert:
                    continue
                k = cert[field]
                assert vector(k, 6) and all(dot(row, k) >= 1 for row in forms), (slot, case_id, field)
                exact_geometry(points, k, template, grid=field == "grid")
                if field == "direction":
                    feasible.append((case_id, forms))
                    stats["feasible"] += 1
                else:
                    grid_ids.append(case_id)
                    stats["grid"] += 1
        if len(feasible) > 1:
            multiple.append({"slot": slot, "cases": [i for i, _ in feasible]})
        state = ("noMatch" if not matches else "infeasible" if not feasible
                 else "grid" if grid_ids else "direction")
        hits = results_row["hits"]
        assert len(hits) == results_row["counts"]["embedded"]
        assert witness["randomSuccess"] is bool(hits)
        assert witness["state"] == state and witness["controlPassed"] is bool(hits and grid_ids)
        stats[f"{base['cuts']} {int(bool(hits))} {state}"] += 1
        classes[state] += 1
        if hits:
            assert grid_ids
            exact_geometry(points, hits[0]["tilts"], template, grid=True)
            controls.append(slot)
            for hit in hits:
                k = hit["tilts"]
                assert vector(k, 6) and max(map(abs, k)) <= 60
                assert any(all(dot(row, k)*orientation > 0 for row in forms)
                           for _, forms in feasible for orientation in (1, -1))
                counts["randomHitsSignsChecked"] += 1
        elif feasible:
            new.append({"slot": slot, "origin": base["origin"], "cuts": base["cuts"],
                        "state": state, "cases": [i for i, _ in feasible]})
    assert len(bases) == 300 and stats == witnesses["stats"]
    assert (counts["systems"], stats["infeasible"], stats["feasible"], stats["grid"]) == (322, 269, 53, 52)
    assert len(controls) == 45 and counts["randomHitsSignsChecked"] == 47934
    assert [row["slot"] for row in new] == [24, 28, 44, 49, 63, 95, 188]
    return dict(passed=True, sha256={**files, "witness/check/check.py": sha(Path(__file__))},
                systems=counts["systems"], infeasibleCertificates=stats["infeasible"],
                exactDirections=stats["feasible"], exactGridExamples=stats["grid"],
                basesByState=classes, positiveControlSlots=controls,
                controlsExactGeometry=len(controls), allRandomHitsSigns=counts["randomHitsSignsChecked"],
                newBases=new, multipleFeasibleCases=multiple, zeroPlanarSlots=zero_slots,
                fourthPlaneCoverage=covered,
                scope="Fixed face labels and contour order, scheme A, strict conditions of the standard generator. "
                      "The 21 sign cases were inputs. Only the matching and certificates were independently checked. "
                      "A direction without a grid example does not exclude a grid solution.")


if __name__ == "__main__":
    report = check()
    archived = read(HERE / "report.json")
    # Compare every result, allowing for the different source layout.
    for obj in (archived, report):
        obj.pop("sha256")
    assert report == archived
    print("Verified 322 systems, 269 contradictions, 53 directions and 47,934 random hits (signs).")
