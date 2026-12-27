"""Replay and check saved blind-planes-v1 hits without a gluing template.

Run python -B -m experiments.blind.verify report.json from the repository root.
--check-degenerate replays every draw to verify the degenerate counter too.
Neither mode searches for missing embeddings on the remaining arrangements.
"""

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from experiments.surfaces.verify import cross, dot, pairs, require, unique, verify

ALGORITHM = "blind-planes-v1"
GAMMA = 0x9E3779B97F4A7C15
MASK = (1 << 64) - 1
LAST_TRIAL = 1 << 48


def draw_planes(seed, trial, faces, bound):
    """Recreate one independent SplitMix64 stream, including rejected words."""
    state = (seed + GAMMA * ((trial - 1) << 16)) & MASK
    width = 2 * bound + 1
    reject = (1 << 32) % width

    def coefficient():
        nonlocal state
        while True:
            state = (state + GAMMA) & MASK
            z = state
            z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
            z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
            x = (z ^ (z >> 31)) >> 32
            if x >= reject:
                return x % width - bound

    return [[coefficient() for _ in range(4)] for _ in range(faces)]


def arrangement(planes):
    """Return all homogeneous triple intersections, or None for a bad draw."""
    points = {}
    normals = [row[:3] for row in planes]
    for i, j, k in combinations(range(len(planes)), 3):
        a, b, c = normals[i], normals[j], normals[k]
        bc = cross(b, c)
        w = dot(a, bc)
        if not w:
            return None
        xyz = tuple(planes[i][3]*x + planes[j][3]*y + planes[k][3]*z
                    for x, y, z in zip(bc, cross(c, a), cross(a, b)))
        # Test each 4-set once, at the intersection of its first three planes.
        if any(dot(normals[f], xyz) == planes[f][3]*w for f in range(k+1, len(planes))):
            return None
        points[f"{i}{j}{k}"] = xyz, w
    return points


def check_faces(faces, count, points, *, validation_only=False):
    """Check declared incidence, then the full rational surface and contacts."""
    names = [str(i) for i in range(count)]
    require(isinstance(faces, dict) and set(faces) == set(names), "wrong face labels")
    vertices = {}
    for f, cycle in faces.items():
        require(isinstance(cycle, list), f"face {f}: expected a cycle")
        for label in cycle:
            require(type(label) is str and label in points and f in label,
                    f"face {f}: invalid incident triple {label!r}")
            if label not in vertices:
                xyz, w = points[label]
                vertices[label] = [str(Fraction(x, w)) for x in xyz]
    surface = verify(dict(vertices=vertices, faces=faces), mode="broad",
                     validation_only=validation_only)
    for label, incident in surface["incidence"].items():
        require("".join(sorted(incident)) == label, f"{label}: wrong incidence")
    # Each simple face is determined by its undirected edges. Rotating or
    # reversing any input cycle must not create another hit on this draw.
    key = tuple(frozenset(tuple(sorted(e)) for e in pairs(faces[f])) for f in names)
    return surface["genus"], key


def check(report, *, check_degenerate=False, validation_only=False):
    """Check stored successes and accounting. validation_only skips unused surface metrics."""
    require(isinstance(report, dict) and report.get("algorithm") == ALGORITHM,
            "expected a blind-planes-v1 report")
    for key in ("seed", "faces", "bound", "start", "trials", "genus"):
        require(type(report.get(key)) is int, f"invalid {key}")
    seed, count, bound = report["seed"], report["faces"], report["bound"]
    start, trials, target = report["start"], report["trials"], report["genus"]
    stop = start + trials
    require(0 <= seed <= MASK, "seed outside uint64")
    require(4 <= count <= 8 and 1 <= bound <= 128, "invalid faces or bound")
    require(1 <= start < stop <= LAST_TRIAL + 1, "invalid trial range")
    require(target >= -1, "invalid genus")
    counts, hits = report.get("counts"), report.get("hits")
    require(isinstance(counts, dict) and counts.keys() == {"degenerate", "empty", "found"}
            and all(type(n) is int and n >= 0 for n in counts.values())
            and sum(counts.values()) == trials, "invalid trial counts")
    require(isinstance(hits, list), "expected hits array")

    by_genus = Counter()
    previous, found = start - 1, 0
    for index, hit in enumerate(hits):
        require(isinstance(hit, dict), f"hit {index}: expected an object")
        trial = hit.get("trial")
        require(type(trial) is int and start <= trial < stop and previous <= trial,
                f"hit {index}: invalid or unordered trial")
        if trial != previous:
            planes = draw_planes(seed, trial, count, bound)
            points = arrangement(planes)
            require(points is not None, f"trial {trial}: degenerate arrangement")
            seen = set()
            previous = trial
            found += 1
        actual = hit.get("planes")
        require(actual == planes and all(type(x) is int for row in actual for x in row),
                f"trial {trial}: planes disagree with seed")
        try:
            genus, key = check_faces(hit.get("faces"), count, points,
                                     validation_only=validation_only)
        except ValueError as exc:
            raise ValueError(f"trial {trial}: {exc}") from exc
        require(target == -1 or genus == target, f"trial {trial}: unexpected genus {genus}")
        require(key not in seen, f"trial {trial}: duplicate embedding")
        seen.add(key)
        by_genus[str(genus)] += 1
    require(found == counts["found"], "found must count distinct successful trials")
    if check_degenerate:
        bad = sum(arrangement(draw_planes(seed, t, count, bound)) is None
                  for t in range(start, stop))
        require(bad == counts["degenerate"], "incorrect degenerate count")
    return dict(algorithm=ALGORITHM, seed=seed, faces=count, bound=bound,
                start=start, trials=trials, genus=target, found=found,
                verifiedHits=len(hits), byGenus=dict(by_genus),
                degenerateChecked=check_degenerate)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--check-degenerate", action="store_true",
                        help="also replay all draws to check the degenerate count")
    args = parser.parse_args()
    try:
        raw = args.report.read_bytes()
        report = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
        result = check(report, check_degenerate=args.check_degenerate)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    result["sha256"] = hashlib.sha256(raw).hexdigest()
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
