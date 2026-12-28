"""Independent exact reconstruction for step 10.3, using only the standard library.

Input is a JSON array, each item with "scheme" (1..16 in catalogue order,
"tetrahedron" or "szilassi") and "planes". The i-th row [a,b,c,d] means
a*x + b*y + c*z = d. Use integers, face indices starting at zero.
Output is one JSON array in the same order. For example:

    python -B experiments/strict15/coordinates.py rows.json -o checks.json --details

The boundary test operates on actual projected vertices, without classifying
marks on plane intersection lines. A nonadjacent side pair counts once per
face, including endpoint contacts in nongeneric inputs. A missing designated
vertex makes all crossing counts undefined (null). "strict" requires the full
independent surfaces verifier even in --fast mode.
"""

import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import sys

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from experiments.strict15 import audit
from experiments.surfaces import verify as exact


@lru_cache(maxsize=18, typed=True)
def topology(scheme):
    if type(scheme) is int and 1 <= scheme <= 16:
        n = 15
        word = list(audit.inputs()["maps"])[scheme-1]
    elif scheme in ("tetrahedron", "szilassi"):
        n, word, _ = audit.model_words(scheme)
    else:
        raise ValueError("expected scheme 1..16, tetrahedron or szilassi")
    rows = audit.reconstruct(n, word)
    labels = {tuple(int(c, 16) for c in v): v for v in word.split()}
    return rows["faces"], labels


def vertices(planes, labels):
    """Integer homogeneous coordinates (X,Y,Z,W), with W positive.

    Every triple of normals must be independent in general position.
    Then four planes concur iff their last plane contains the unique
    intersection of their first three. Non-designated degeneracies are
    reported separately and do not by themselves invalidate a surface.
    """
    n = len(planes)
    normals = [row[:3] for row in planes]
    h = [row[3] for row in planes]
    cross = {(i, j): exact.cross(normals[i], normals[j])
             for i, j in combinations(range(n), 2)}
    pts = {}
    general = True
    for i, j, k in combinations(range(n), 3):
        a, b, c = cross[j, k], cross[i, k], cross[i, j]
        u, v, t = normals[i]
        w = u*a[0] + v*a[1] + t*a[2]
        name = labels.get((i, j, k))
        if not w:
            general = False
            if name is not None:
                return {}, False, name
            continue
        if name is None and (not general or k+1 == n):
            continue
        r, s, q = h[i], h[j], h[k]
        x = r*a[0] - s*b[0] + q*c[0]
        y = r*a[1] - s*b[1] + q*c[1]
        z = r*a[2] - s*b[2] + q*c[2]
        if general:
            for other in range(k+1, n):
                f, g, l, d = planes[other]
                if f*x + g*y + l*z == w*d:
                    general = False
                    break
        if name is not None:
            div = gcd(x, y, z, w)
            if w < 0:
                div = -div
            pts[name] = (x//div, y//div, z//div, w//div)
    return pts, general, None


@lru_cache(maxsize=3)
def nonadjacent(size):
    return [(i,j) for i,j in combinations(range(size), 2)
            if j-i not in (1, size-1)]


def boundary(row, points, plane):
    """Flatten the face by dropping one coordinate with nonzero normal.

    Each vertex retains its own positive denominator.
    """
    axis = next(t for t in range(3) if plane[t])
    polygon = [points[v] for v in row]
    # Homogeneous oriented lines avoid scaling all points to a single
    # (potentially enormous) denominator. W>0 preserves orientation.
    xy = [(p[(axis+1) % 3], p[(axis+2) % 3], p[3]) for p in polygon]
    sides = list(audit.pairs(xy))
    signs = []
    regular = len(set(xy)) == len(xy)
    for i, (a, b) in enumerate(sides):
        u, v, w = exact.cross(a, b)
        values = [u*x + v*y + w*z for x,y,z in xy]
        if not values[i-1]:
            regular = False
        signs.append(values)

    def between(a, b, point):
        for d in (0, 1):
            t = point[d]
            if ((a[d]*point[2] - t*a[2]) * (b[d]*point[2] - t*b[2])) > 0:
                return False
        return True

    hits = []
    for i, j in nonadjacent(len(row)):
        a, b = sides[i]
        c, d = sides[j]
        u, v = signs[i][j], signs[i][(j+1) % len(row)]
        w, z = signs[j][i], signs[j][(i+1) % len(row)]
        if (u*v < 0 and w*z < 0
                or not u and between(a,b,c) or not v and between(a,b,d)
                or not w and between(c,d,a) or not z and between(c,d,b)):
            hits.append((i, j))
    return hits, regular


def contacts(faces, planes, xyz, good):
    """Compare exact sections of filled disks, restricted to simple faces."""
    equations = {f: (row[:3], row[3]) for f, row in zip(faces, planes)}
    bad = []
    for f, g in combinations(good, 2):
        edge = sorted(set(faces[f]) & set(faces[g]))
        try:
            exact.intersect(f, g, faces, equations, xyz, [edge])
        except exact.Invalid as exc:
            if "intersection differs" not in str(exc):
                raise
            bad.append([int(f, 16), int(g, 16)])
    return bad


def check(record, *, fast=False, details=False):
    """Return diagnostics for one candidate. Do not silently drop bad rows."""
    scheme, planes = record["scheme"], record["planes"]
    faces, labels = topology(scheme)
    if len(planes) != len(faces) or any(
        len(p) != 4 or any(type(c) is not int for c in p) or not any(p[:3])
        for p in planes
    ):
        raise ValueError("expected one integer [a,b,c,d] row per face, nonzero normal")
    pts, general, singular = vertices(planes, labels)
    out = dict(scheme=scheme, generalPosition=general, crossings=None,
               simple=None, perFace=None, contacts=None, strict=False, genus=None)
    if singular is not None:
        out["error"] = "no unique point for vertex " + singular
        return out
    counts, good, hits, collapsed = [], [], [], []
    for i, (f, row) in enumerate(faces.items()):
        pairs, regular = boundary(row, pts, planes[i])
        counts.append(len(pairs))
        if not regular:
            collapsed.append(i)
        elif not pairs:
            good.append(f)
        if details:
            hits.extend([i, a, b] for a, b in pairs)
    out.update(crossings=sum(counts), perFace=counts, simple=len(good),
               degenerateFaces=collapsed)
    all_simple = len(good) == len(faces)
    if fast and not details and not all_simple:
        return out
    xyz = {v: tuple(Fraction(t, p[3]) for t in p[:3]) for v, p in pts.items()}
    if not fast or all_simple:
        bad = contacts(faces, planes, xyz, good)
        total = len(good)*(len(good)-1)//2
        out["contacts"] = dict(tested=total, bad=len(bad), proper=total-len(bad))
        if details:
            out["badPairs"] = bad
    if all_simple or details:
        model = dict(vertices={v: list(map(str, p)) for v, p in xyz.items()},
                     faces={f: cycle[:] for f, cycle in faces.items()})
        if details:
            out.update(model=model, crossingPairs=hits)
        if all_simple:
            try:
                result = exact.verify(model, mode="strict", validation_only=True)
            except exact.Invalid as exc:
                out["error"] = str(exc)
            else:
                if out["contacts"]["bad"]:
                    raise ValueError("contact and strict verifiers disagree")
                out.update(strict=True, genus=result["genus"])
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, help="JSON file, default stdin")
    parser.add_argument("-o", "--output", type=Path)
    parser.add_argument("--fast", action="store_true", help="skip partial contact checks")
    parser.add_argument("--details", action="store_true", help="add rational model and offending sides")
    args = parser.parse_args()
    text = args.input.read_text(encoding="utf-8-sig") if args.input else sys.stdin.read()
    rows = json.loads(text, object_pairs_hook=audit.unique)
    if not isinstance(rows, list):
        parser.error("input must be a JSON array")
    result = [check(row, fast=args.fast, details=args.details) for row in rows]
    data = json.dumps(result, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"
    if args.output:
        args.output.write_text(data, encoding="utf-8", newline="\n")
    else:
        sys.stdout.write(data)


if __name__ == "__main__":
    main()
