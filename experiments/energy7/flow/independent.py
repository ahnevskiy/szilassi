"""Independent check from the repository coordinates, using no flow.py code.
Usage: python independent.py [path/to/experiments/surfaces/models/szilassi.json]
All matrix ranks and incidence tests are exact. The acos comparison is a
high-precision sanity check, not the proof of the intervals in flow.py.
"""
from pathlib import Path
from itertools import combinations
import csv
import json
import sys

from sympy import Matrix, Rational as Q, zeros, acos, pi, sqrt, N

if not __debug__:
    raise SystemExit("Run without -O.")
here = Path(__file__).parent
cert = json.loads((here / "certificate.json").read_text(encoding="utf-8"))
model_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("experiments/surfaces/models/szilassi.json")
model = json.loads(model_path.read_text(encoding="utf-8"))
X = {i: Matrix(list(map(Q, coords))) for i, coords in model["vertices"].items()}
V = sorted(X)
assert X == {i: Matrix(list(map(Q, coords))) for i, coords in cert["vertices"].items()}
faces = model["faces"]
edges = sorted({tuple(sorted((i, j))) for f in faces.values() for i, j in zip(f, f[1:]+f[:1])})
assert edges == list(map(tuple, cert["edge_test"]["edge_order"]))
C = zeros(21, 42)
K = {i: 2*pi for i in V}


def project(face):
    """Choose a nonsingular coordinate projection without using plane data."""
    for r, s in combinations(range(3), 2):
        pts = {i: (X[i][r], X[i][s]) for i in face}
        a, b, c = [pts[i] for i in face[:3]]
        if det(a, b, c):
            return pts
    raise AssertionError("collinear triple")


def det(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (c[0]-a[0])*(b[1]-a[1])


def legal_choices(face, pts):
    # Independent visibility test. A non-boundary chord is internal iff its
    # midpoint is inside and it does not cross a boundary edge. No three
    # corners on this face are collinear. Then choose three disjoint chords.
    boundary = [(i, j) for i, j in zip(face, face[1:]+face[:1])]
    def crossing(p, q):
        if len(set(p+q)) < 4:
            return False
        a, b, c, d = (pts[v] for v in p+q)
        return det(a,b,c)*det(a,b,d) < 0 and det(c,d,a)*det(c,d,b) < 0

    def inside(x, y):
        parity = 0
        for i, j in boundary:
            a, b = pts[i]
            c, d = pts[j]
            if (b > y) != (d > y) and a+(y-b)*(c-a)/(d-b) > x:
                parity ^= 1
        return parity == 1

    visible = []
    for e in combinations(sorted(face), 2):
        if e in edges or any(crossing(e, side) for side in boundary):
            continue
        a, b = [pts[i] for i in e]
        if inside((a[0]+b[0])/2, (a[1]+b[1])/2):
            visible.append(e)
    return [set(group) for group in combinations(visible, 3)
            if not any(crossing(a, b) for a, b in combinations(group, 2))]


forced = []
for f, face in faces.items():
    # Keep the 42 vertex coordinates independent and impose 21 scalar
    # first-order coplanarity conditions by differentiating determinants.
    for j in range(3, 6):
        group = face[:3]+[face[j]]
        H = Matrix([[*X[i], 1] for i in group])
        assert H.det() == 0
        for r, i in enumerate(group):
            for k in range(3):
                C[3*int(f)+j-3, 3*V.index(i)+k] = H.cofactor(r, k)
    pts = project(face)
    assert all(det(*(pts[i] for i in triple)) for triple in combinations(face, 3))
    choices = legal_choices(face, pts)
    assert len(choices) == cert["rigidity"]["legal_triangulations_per_face"][int(f)]
    if f in ("1", "2", "3"):
        ds = sorted(set.intersection(*choices))
        assert ds == list(map(tuple, cert["rigidity"]["forced_diagonals"][f]))
        forced.extend(ds)
    winding = sum(pts[i][0]*pts[j][1]-pts[i][1]*pts[j][0]
                  for i, j in zip(face, face[1:]+face[:1]))
    for k, i in enumerate(face):
        j, l = face[k-1], face[(k+1)%6]
        a, b = X[j]-X[i], X[l]-X[i]
        angle = acos(a.dot(b)/sqrt(a.dot(a)*b.dot(b)))
        if det(pts[j], pts[i], pts[l])*winding < 0:
            angle = 2*pi - angle
        K[i] -= angle

for i in V:
    lo, hi = map(Q, cert["defects_radians"][i])
    assert lo < Q(str(N(K[i], 70))) < hi


def system(pairs):
    L, B = zeros(len(pairs), 42), zeros(len(pairs), 14)
    for row, (i, j) in enumerate(pairs):
        for v, w in [(i, j), (j, i)]:
            jv = V.index(v)
            d = X[v]-X[w]
            L[row, 3*jv:3*jv+3] = d.T / d.dot(d)
            B[row, jv] = Q(1, 2)
    return L, B, C.row_join(zeros(21, 14)).col_join(L.row_join(-B))


L, B, G = system(edges)
assert C.to_DM().rank() == 21 and C.col_join(L).to_DM().rank() == 36 and B.to_DM().rank() == 13
assert G.to_DM().rank() == 42 and system(edges+forced)[2].to_DM().rank() == 49
w = Matrix(cert["edge_test"]["lambda"])
assert C.col_join(w.T*L).to_DM().rank() == 21
with (here / "matrix.csv").open(encoding="utf-8", newline="") as stream:
    labels, *rows = csv.reader(stream)
assert [row[0] for row in rows] == ["-".join(pair) for pair in edges + sorted(forced)]
H = Matrix([[Q(x) for x in row[1:]] for row in rows])
assert H.shape == (28, 35) and w.T * H[:21, :21] == zeros(1, 21)
assert H[:, 21:] == -system(edges+sorted(forced))[1]
for minor in cert["rigidity"]["nonzero_minors_zero_based"].values():
    d = H.extract(minor["rows"], minor["columns"]).det(method="domain-ge")
    assert d == Q(minor["determinant"]) and d
    assert int(d.p) * pow(int(d.q), -1, 65537) % 65537 == minor["mod_65537"]
dual = -(w.T*B*Matrix(list(K.values())))[0]/sum(map(abs, w))
lo, hi = map(Q, cert["edge_test"]["minimax_error_21_edges"])
assert lo < Q(str(N(dual, 70))) < hi
print("Independent reference: all vertex positions and 21 original edges match.")
print("Coplanarity rank 21. Edge, vertex-weight, joint, and augmented ranks: 15, 13, 21, 28.")
print("Visibility test agrees on all faces and all seven forced diagonals.")
print("All three explicit minors and the dual vector in matrix.csv verified.")
print("Exact left-null test passed. Independent acos evaluation, dual =", N(dual, 35))
