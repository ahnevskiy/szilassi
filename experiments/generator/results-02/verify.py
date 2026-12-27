"""Check the published branch 02 data without running a new random search."""
import argparse
import csv
import gzip
import hashlib
import json
import lzma
import statistics
import sys
import textwrap
from collections import Counter
from fractions import Fraction
from itertools import accumulate
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))

from experiments.generator.base_shapes import TEMPLATE, lift, profile
from experiments.generator.verify_search import OUTCOMES, check_sample
from experiments.hull.check import reconstruct
from experiments.surfaces.verify import verify

if not __debug__:
    raise RuntimeError("Run without -O so all checks are active")

MASK = (1 << 64) - 1
DRAWS = 1_000_000


def load(path):
    return json.loads(path.read_bytes())


def mix64(x):
    x = ((x ^ (x >> 30)) * 0xbf58476d1ce4e5b9) & MASK
    x = ((x ^ (x >> 27)) * 0x94d049bb133111eb) & MASK
    return x ^ (x >> 31)


def tilts(id0, seed):
    """The first six counter-v1 draws for a fixed base, with rejection."""
    counter = ((id0 << 32) + mix64(seed & MASK)) & MASK
    result = []
    while len(result) < 6:
        v = mix64((counter + 0x9e3779b97f4a7c15) & MASK) >> 32
        counter = (counter + 1) & MASK
        if v >= (1 << 32) % 121:
            result.append(v % 121 - 60)
    return result


def compare_studies():
    old = load(HERE / "legacy-2020/replay.json")
    assert old["globalSeed"] == 20261227 and old["attempts"] == 100000
    assert [h["index"] for h in old["hits"]] == [37437, 94680]
    assert old["control"]["index"] == 65952
    for hit in old["hits"] + [old["control"]] + load(HERE / "grid-study/tiny.json"):
        check_sample(dict(hit, series="C"), 4 if hit["series"] == "tiny" else 17,
                     25, Fraction(1), TEMPLATE)

    for folder, source, table, column, expected in (
        ("grid-study", "grids", "summary", "widths", [2, 20, 20, 29, 49, 48, 51]),
        ("tilt-study", "extended", "extended-summary", "levels", [146, 155, 150, 155, 153, 150]),
    ):
        data = load(HERE / folder / (source + ".json"))
        summary = load(HERE / folder / (table + ".json"))
        assert list(data["runs"]) == list(map(str, data["seeds"]))
        for j, (size, total) in enumerate(zip(data[column], expected, strict=True)):
            width, levels = (size, 25) if column == "widths" else (65, size)
            counts = Counter()
            winners = set()
            for seed, rows in data["runs"].items():
                row = rows[j]
                assert sum(row["Counts"].values()) == data["trialsPerSeed"]
                assert row["Counts"]["embedded"] == len(row["Hits"] or [])
                counts.update(row["Counts"])
                for h in row["Hits"] or []:
                    assert 1 <= h["index"] <= data["trialsPerSeed"]
                    winners.add((seed, h["index"]))
                    k = h["tilts"]
                    assert max(map(abs, k)) <= (127 if levels == 128 else levels // 2)
                    assert levels != 128 or all(t % 2 for t in k)
                    assert all(0 <= v < width for p in h["contour"] for v in p)
                    # Historical runs stored the unscaled integer coefficients.
                    assert h["planes"] == lift(h["contour"], k, 25)
                    model = reconstruct(h, TEMPLATE)
                    result = verify(model, mode="strict")
                    assert result["genus"] == 1 and result["pairCounts"] == {"1": 21}
            assert counts == summary[str(size)]["counts"]
            assert len(winners) == counts["embedded"] == total
            if column == "levels" and size == 25:
                original = winners
            if column == "levels" and size == 128:
                assert len(original & winners) == 109
        print(folder, "verified", sum(expected), "embeddings")


def check_catalog():
    gpu = HERE / "gpu-study"
    catalog = load(HERE.parent / "base-catalog.json")
    rows, = [g["rows"] for g in catalog if g["source"] == "standard" and g["seed"] == 0]
    assert [i - 1 for i, _, _ in rows] == load(gpu / "billion-hits.json")
    assert len(rows) == load(gpu / "bench.json")["billion"]["hits"] == 8264
    for filename in ("equal.json", "equal-100m.json"):
        record = load(gpu / filename)
        assert sum(i <= record["attempts"] for i, _, _ in rows) == record["hits"]
    bench = load(gpu / "equal.json")
    assert statistics.median(bench["cpu"]) / statistics.median(bench["hybrid"]) == bench["speedup"]
    ranked = [[], [], []]
    for i, flat, k in rows:
        q = list(map(list, zip(flat[::2], flat[1::2])))
        priority = hashlib.sha256(f"fixed-base-01/{i}".encode("ascii")).digest()
        ranked[profile(q)].append((priority, i, q, k))
    return [(i, q, k) for group in ranked for _, i, q, k in sorted(group)[:100]]


def check_fixed(name, archive=None, replay=False):
    folder = HERE / name
    bases = load(folder / "bases.json")
    summary = load(folder / "summary.json")
    audit = load(folder / "verification.json")
    assert hashlib.sha256((folder / "bases.json").read_bytes()).hexdigest() == audit["sha256"]["bases.json"]
    with (folder / "per-base.csv").open(encoding="utf-8", newline="") as stream:
        table = list(csv.DictReader(stream))
    assert len(bases) == len(table) == 300
    if archive:
        run = load(folder / "run.json")
        gaps = json.loads(lzma.decompress((folder / "trial-gaps.json.xz").read_bytes()))
        assert len(gaps) == 300
        # Reconstruct the original Go JSON in slot order, one row at a time.
        digest = hashlib.sha256((json.dumps(run, indent=2)[:-2] + ',\n  "rows": [\n').encode())
    else:
        raw = gzip.decompress((folder / "results.json.gz").read_bytes())
        assert hashlib.sha256(raw).hexdigest() == audit["sha256"]["results.json"]
        run = json.loads(raw)
        assert len(run["rows"]) == 300
    assert run["differences"] == 0 and run["verified"] == DRAWS * len(table)
    assert run["drawsPerBase"] == DRAWS and run["seed"] == audit["seed"]
    totals = [Counter() for _ in range(3)]
    successful = [0, 0, 0]
    for slot, (b, r) in enumerate(zip(bases, table, strict=True)):
        for field in ("slot", "origin", "cuts"):
            assert b[field] == int(r[field])
        q = b["contour"]
        assert q == [[int(r[f"x{i}"]), int(r[f"y{i}"])] for i in range(6)]
        assert profile(q) == b["cuts"] == slot // 100 and b["slot"] == slot
        counts = {key: int(n) for key, n in r.items() if key in OUTCOMES}
        assert counts.keys() == OUTCOMES and sum(counts.values()) == int(r["trials"]) == DRAWS
        totals[b["cuts"]].update(counts)
        successful[b["cuts"]] += counts["embedded"] > 0
        if archive:
            assert (b["origin"], q, b["originalTilts"]) == archive[slot]
            assert all(type(g) is int and g > 0 for g in gaps[slot])
            trials = list(accumulate(gaps[slot]))
            if replay:
                hits = [dict(trial=t, tilts=tilts(slot * DRAWS + t - 1, run["seed"])) for t in trials]
                row = dict(slot=slot, origin=b["origin"], cuts=b["cuts"], counts=counts, hits=hits)
                if slot:
                    digest.update(b",\n")
                digest.update(textwrap.indent(json.dumps(row, indent=2), "    ").encode())
        else:
            row = run["rows"][slot]
            assert row["counts"] == counts and row["origin"] == b["origin"]
            trials = [h["trial"] for h in row["hits"]]
            assert trials == sorted(set(trials))
            for h in row["hits"]:
                assert h["tilts"] == tilts(slot * DRAWS + h["trial"] - 1, run["seed"])
        assert len(trials) == counts["embedded"]
        assert not trials or 1 <= trials[0] <= trials[-1] <= DRAWS
        assert r["firstSuccess"] == (str(trials[0]) if trials else "")
    if archive and replay:
        digest.update(b"\n  ]\n}\n")
        assert digest.hexdigest() == audit["sha256"]["results.json"]
        print("Reconstructed archive matches its original SHA-256.")
    assert sum(totals, Counter()) == Counter(audit["counts"])
    assert successful == [g["nonzero"] for g in summary["groups"]]
    for group, counts in zip(summary["groups"], totals, strict=True):
        assert counts == group["counts"] and group["hits"] == counts["embedded"]
    print(name, successful, "successful bases,", audit["counts"]["embedded"], "successful attempts")


def check_seven():
    folder = HERE / "fixed-base-02"
    models = load(folder / "witness/seven-models.json")["models"]
    assert [m["origin"] for m in models] == [6685, 6876, 10484, 11905, 15634, 21886, 556]
    bases = load(folder / "bases.json")
    for m in models:
        b = bases[m["slot"]]
        assert m["origin"] == b["origin"] and m["contour"] == b["contour"]
        levels = 167 if m["origin"] == 15634 else 121
        assert levels == m["levels"] and Fraction(m["step"]) == Fraction(12, levels // 2)
        sample = dict(m, series="C")
        check_sample(sample, 65, levels, Fraction(m["step"]), TEMPLATE)
        rebuilt = reconstruct(sample, TEMPLATE)
        assert all(rebuilt[f] == m[f] for f in ("vertices", "faces"))
    print("Verified all seven additional exact models.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-archive", action="store_true",
                        help="also regenerate all 1,605,889 sets of six tilt indices and hash the full record")
    args = parser.parse_args()
    compare_studies()
    check_fixed("fixed-base-01", check_catalog(), args.replay_archive)
    check_fixed("fixed-base-02")
    check_seven()
