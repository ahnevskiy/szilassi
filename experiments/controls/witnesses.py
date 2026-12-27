"""Opt-in import of pinned, external, rational face-plane witnesses."""

import argparse
import hashlib
import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from experiments.hull.check import check_model, solve
from experiments.surfaces.verify import load, pairs, require, unique, verify

HERE = Path(__file__).resolve().parent
REVISION = "92e37b346eceea2cb39296a40efa228518524ebf"
PREFIX = "research/12-faced-polyhedron/witnesses/"
URL = f"https://raw.githubusercontent.com/kaoalllex/polyhedrons/{REVISION}/{PREFIX}"


def read_source(name, expected, directory=None):
    """Treat the pinned file strictly as data. Never load code or follow source fields."""
    require(not Path(name).is_absolute() and ".." not in Path(name).parts, "unsafe path")
    if directory is not None:
        raw = (directory / name).read_bytes()
    else:
        with urllib.request.urlopen(URL+name, timeout=30) as response:
            raw = response.read(1_000_000)
    header = f"blob {len(raw)}\0".encode("ascii")
    actual = hashlib.sha1(header+raw, usedforsecurity=False).hexdigest()
    require(actual == expected, f"{name}: Git blob ID mismatch, check line endings")
    return json.loads(raw, object_pairs_hook=unique)


def convert(data):
    """Reconstruct corners from consecutive edge-neighbor labels, including repeats."""
    planes, links = data["planes"], data["links"]
    require(all(len(p) == 4 and all(type(v) is int for v in p) for p in planes),
            "integer plane rows expected")
    require(set(links) == set(map(str, range(len(planes)))), "incomplete face index")
    faces, vertices = {}, {}
    for i in range(len(planes)):
        walk = links[str(i)]
        require(all(type(k) is int and 0 <= k < len(planes) for k in walk),
                f"{i}: invalid neighbor index")
        cycle = []
        for j, k in pairs(walk):
            key = tuple(sorted((i, j, k)))
            require(len(set(key)) == 3, f"{i}: invalid corner {key}")
            label = ",".join(map(str, key))
            if label not in vertices:
                a, b, c, e = zip(*(planes[n] for n in key))
                xyz = solve((a, b, c), tuple(-d for d in e))
                require(xyz is not None, f"{label}: singular plane triple")
                vertices[label] = list(map(str, xyz))
            cycle.append(label)
        faces[str(i)] = cycle
    return dict(vertices=vertices, faces=faces)


def analyze(data):
    model = convert(data)
    report = verify(model, "surface")
    require("genus" not in data or data["genus"] == report["genus"], "genus mismatch")
    result = {k: report[k] for k in ("V", "E", "F", "genus", "strict", "broad", "pairCounts")}
    result["valences"] = sorted(set(report["valence"].values()))
    if not report["broad"]:
        result["firstMissing"] = next(c["faces"] for c in report["contacts"] if not c["edges"])
    require(result["valences"] == [3], "not trivalent")
    # Only the 264-vertex benchmark uses the reduced hull candidate set.
    # Strict supporting functions and all remaining convex combinations
    # are still verified against the full geometry by check_model.
    mode = "broad" if report["broad"] else "surface"
    hull = check_model(model, mode, prune=report["F"] >= 24)
    positive = {
        v: {w: xyz.count("0") for w, xyz in record["witnesses"].items()}
        for v, record in hull["nonextreme"].items() if record["positive"]
    }
    result.update(H=hull["H"], R=hull["R"], positiveNonextreme=positive,
                  noWitness=sorted(v for v, row in positive.items() if not row))
    if hull["H"] == 4:
        # Unique barycentric coordinates in the verified tetrahedral hull.
        result["hullVertices"] = sorted(hull["supports"])
        result["positiveHullFaceDimension"] = {}
        for v, witnesses in positive.items():
            row = hull["nonextreme"][v]
            face = set(row["weights"])
            result["positiveHullFaceDimension"][v] = len(face)-1
            if len(face) == 2:
                def on_edge(w):
                    if w in hull["supports"]:
                        return w in face
                    return set(hull["nonextreme"][w]["weights"]) <= face

                tangent = [u for u in row["neighbors"] if on_edge(u)]
                require(bool(tangent) == bool(witnesses), f"{v}: hull edge criterion")
                require(all(on_edge(w) and n == 2 for w, n in witnesses.items()),
                        f"{v}: unexpected witness off the hull edge")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--online", action="store_true", help="read pinned raw JSON from GitHub")
    source.add_argument("--directory", type=Path, help="byte-identical local witnesses directory")
    parser.add_argument("--file", help="verify a single relative path in blobs.json")
    parser.add_argument("--json", action="store_true", help="emit measurements only")
    args = parser.parse_args()
    manifest = load(HERE / "blobs.json")
    if args.file is not None:
        if args.file not in manifest:
            parser.error("unknown file")
        manifest = {args.file: manifest[args.file]}
    results = {}
    with ThreadPoolExecutor(max_workers=4) as pool:
        tasks = {name: pool.submit(read_source, name, sha, args.directory)
                 for name, sha in manifest.items()}
        for name, task in tasks.items():
            try:
                row = results[name] = analyze(task.result())
            except (OSError, ValueError, KeyError) as err:
                parser.error(f"{name}: {err}")
            if not args.json:
                print(name, f"F={row['F']} g={row['genus']} H={row['H']}",
                      f"missing={row['pairCounts'].get('0', 0)}",
                      f"positive_nonextreme={len(row['positiveNonextreme'])}",
                      f"without_witness={len(row['noWitness'])}", flush=True)
    if args.json:
        print(json.dumps(results, indent=2, sort_keys=True))
    else:
        expected = load(HERE / "results.json")
        if any(row != expected.get(name) for name, row in results.items()):
            sys.exit("Measurements differ from the stored report.")
        print(f"Verified {len(results)} pinned files.")


if __name__ == "__main__":
    main()
