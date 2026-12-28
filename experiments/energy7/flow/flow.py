"""First-order test of conformal vertex scaling, reference(2), scheme A.
Standard library only. Exact rational arithmetic throughout the certificate.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
import csv
import json
import sys

# cmd/szilassi/flow.js: n_f . x = d_f
PLANES = ((0, 0, 1, 0), (6, 0, 2, 6), (0, 2, -1, 6), (-2, 2, -3, 6),
          (-6, 0, 2, 6), (0, -2, -1, 6), (2, -2, -3, 6))
FACES = [row.split() for row in (
    '012 023 034 045 056 016', '012 016 136 135 145 124',
    '023 012 124 246 256 235', '034 023 235 135 136 346',
    '045 034 346 246 124 145', '056 045 145 135 235 256',
    '016 056 256 246 346 136')]
V = sorted({i for face in FACES for i in face})
E = [(i, j) for i, j in combinations(V, 2) if len(set(i) & set(j)) == 2]


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y, strict=True))


def cross(x, y):
    return tuple(x[(k+1)%3]*y[(k+2)%3] - x[(k+2)%3]*y[(k+1)%3] for k in range(3))


def transpose(A):
    return [list(row) for row in zip(*A, strict=True)]


def rref(A):
    M = [list(map(Q, row)) for row in A]
    pivots = []
    m, n = len(M), len(M[0])
    for j in range(n):
        k = len(pivots)
        p = next((p for p in range(k, m) if M[p][j]), None)
        if p is None:
            continue
        M[k], M[p] = M[p], M[k]
        M[k] = [t/M[k][j] for t in M[k]]
        for i in range(m):
            if k != i and M[i][j]:
                M[i] = [x-M[i][j]*y for x, y in zip(M[i], M[k])]
        pivots.append(j)
    return M, pivots


def rank(A):
    return len(rref(A)[1])


def full_minor(A):
    """Explicit row and column indices and exact value of a full-rank minor."""
    cols = rref(A)[1]
    rows = rref(transpose(A))[1]
    assert len(rows) == len(cols)
    H = [[A[i][j] for j in cols] for i in rows]
    value = Q(1)
    for j in range(len(H)):
        k = next(k for k in range(j, len(H)) if H[k][j])
        H[j], H[k] = H[k], H[j]
        value *= H[j][j]*(1 if k == j else -1)
        for i in range(j+1, len(H)):
            ratio = H[i][j]/H[j][j]
            H[i] = [x-ratio*y for x,y in zip(H[i], H[j])]
    assert value
    return {"rows": rows, "columns": cols, "determinant": str(value), "mod_65537": mod(value)}


def kernel(A):
    M, pivots = rref(A)
    out = []
    for j in range(len(M[0])):
        if j in pivots:
            continue
        x = [Q(0)]*len(M[0])
        x[j] = Q(1)
        for k, i in enumerate(pivots):
            x[i] = -M[k][j]
        scale = lcm(*(a.denominator for a in x))
        w = [int(a*scale) for a in x]
        g = gcd(*w)
        out.append([a//g for a in w])
    return out


def vertices_and_velocities():
    X, T = {}, {}
    N = [p[:3] for p in PLANES]
    for v in V:
        F = list(map(int, v))
        # Column l of inverse of the three incidence normals.
        dual = {}
        for k, f in enumerate(F):
            z = cross(N[F[(k+1)%3]], N[F[(k+2)%3]])
            dual[f] = tuple(Q(t, dot(N[f], z)) for t in z)
        x = X[v] = tuple(sum(PLANES[f][3]*dual[f][l] for f in F) for l in range(3))
        T[v] = []
        for f, n in enumerate(N):
            # Fix the first nonzero normal coordinate. On this plane the
            # other two spatial coordinates are independent affine parameters.
            pivot = next(k for k in range(3) if n[k])
            affine = [1] + [x[k] for k in range(3) if k != pivot]
            for a in affine:
                T[v].append(tuple(a*t for t in dual.get(f, (0, 0, 0))))
    return X, T


def derivatives(edges, X, T):
    A, B = [], []
    for i, j in edges:
        d = sub(X[i], X[j])
        A.append([dot(d, sub(t, u))/dot(d, d) for t, u in zip(T[i], T[j])])
        B.append([Q(int(v in (i, j)), 2) for v in V])
    return A, B


def joined(A, B):
    """Linearization of log length minus the average endpoint weight."""
    return [a + [-b for b in row] for a, row in zip(A, B, strict=True)]


def orient(face, X):
    # Twice signed polygon area as an axial vector. The vertex order fixes
    # the positive normal used both for triangle orientations and for turns.
    z = [cross(X[i], X[j]) for i, j in zip(face, face[1:]+face[:1])]
    n = tuple(map(sum, transpose(z)))
    assert dot(n, n) > 0
    return n


def check_reference(X, T):
    assert len(V) == 14 and len(E) == 21
    assert len(set(X.values())) == 14
    for v in V:
        for f, p in enumerate(PLANES):
            assert (dot(p[:3], X[v]) == p[3]) == (str(f) in v)
            if str(f) not in v:
                continue
            pivot = next(k for k in range(3) if p[k])
            affine = [1] + [X[v][k] for k in range(3) if k != pivot]
            for j, t in enumerate(T[v]):
                assert dot(p[:3], t) == (affine[j%3] if j//3 == f else 0)
    all_pairs = []
    for f, face in enumerate(FACES):
        assert sorted(face) == [v for v in V if str(f) in v]
        n = orient(face, X)
        pairs = list(zip(face, face[1:]+face[:1]))
        all_pairs.extend(pairs)
        def det(i, j, k):
            return dot(n, cross(sub(X[j], X[i]), sub(X[k], X[i])))
        assert all(det(*t) for t in combinations(face, 3))
        for (i, j), (k, l) in combinations(pairs, 2):
            if len({i, j, k, l}) == 4:
                assert det(i, j, k)*det(i, j, l) > 0 or det(k, l, i)*det(k, l, j) > 0
    assert sorted(all_pairs) == sorted(E + [(j, i) for i, j in E])


def triangulations(face):
    """All formal triangulations, splitting at the triangle on the closing side."""
    if len(face) == 2:
        yield []
        return
    for k in range(1, len(face)-1):
        for left in triangulations(face[:k+1]):
            for right in triangulations(face[k:]):
                yield left + right + [(face[0], face[k], face[-1])]


def diagonal_sets(X):
    formal, good = [], []
    for face in FACES:
        n = orient(face, X)
        all_d, good_d = [], []
        for triangles in triangulations(face):
            ds = sorted({e for t in triangles for e in combinations(sorted(t), 2)} - set(E))
            assert len(triangles) == 4 and len(ds) == 3
            all_d.append(tuple(ds))
            if all(dot(n, cross(sub(X[b], X[a]), sub(X[c], X[a]))) > 0
                   for a, b, c in triangles):
                good_d.append(tuple(ds))
        assert len(set(all_d)) == len(all_d) == 14 and good_d
        formal.append(all_d)
        good.append(good_d)
    return formal, good


P = 65537


def mod(q):
    return q.numerator * pow(q.denominator, -1, P) % P


def mod_pivots(rows):
    """Independent row indices, over the prime field F_P."""
    basis, pivots = {}, []
    for k, row in enumerate(rows):
        for j, b in basis.items():
            if row[j]:
                row = [(x-row[j]*y) % P for x, y in zip(row, b)]
        if any(row):
            j = next(i for i, a in enumerate(row) if a)
            inv = pow(row[j], -1, P)
            basis[j] = [(x*inv) % P for x in row]
            pivots.append(k)
            if len(basis) == len(row):
                break
    return pivots


def rigidity(X, T, A, B):
    """Rank 28 at a=2 and generically, using only triangles on faces 1,2,3."""
    C = joined(A, B)
    assert [rank(A), rank(B), rank(C)] == [15, 13, 21]
    formal, good = diagonal_sets(X)
    counts = [len(d) for d in good]
    assert counts == [14, 2, 1, 2, 2, 1, 2]
    chosen = (1, 2, 3)
    forced = [sorted(set.intersection(*map(set, good[f]))) for f in chosen]
    core = sorted(e for group in forced for e in group)
    assert len(core) == 7
    H = C + joined(*derivatives(core, X, T))
    assert rank(H) == 28
    assert all(P % k for k in range(2, isqrt(P)+1))
    cols = mod_pivots([[mod(x) for x in row] for row in transpose(H)])
    assert len(cols) == 28

    # An additional generic result. Test every formal choice on three
    # faces, even if it is not legal at a=2. Restrict its nine new rows to
    # seven selected vectors in ker(C), then reduce these evaluations mod P.
    # Nonsingular evaluations in F_P are also nonsingular over Q.
    W = kernel(C)
    assert len(W) == 14 and all(dot(row, w) == 0 for row in C for w in W)
    D = sorted({e for f in chosen for ds in formal[f] for e in ds})
    extra = joined(*derivatives(D, X, T))
    tests = [[mod(dot(row, w)) for w in W] for row in extra]
    selected = mod_pivots(transpose(tests))
    assert len(selected) == 7
    projected = {e: [row[j] for j in selected] for e, row in zip(D, tests)}
    checked = 0
    for d1, d2, d3 in product(*(formal[f] for f in chosen)):
        rows = [projected[e] for e in d1+d2+d3]
        assert len(mod_pivots(rows)) == 7
        checked += 1
    assert checked == 14**3
    return {
        "ranks_on_21_edges": {"A": 15, "B": 13, "[A,-B]": 21},
        "nonzero_minors_zero_based": {
            "A": full_minor(A), "[A,-B]": full_minor(C), "H": full_minor(H)
        },
        "legal_triangulations_per_face": counts,
        "legal_triangulations_total": prod(counts),
        "forced_diagonals": dict(zip(chosen, forced)),
        "rank_with_forced_diagonals": 28,
        "full_minor_columns_zero_based": cols,
        "prime": P,
        "formal_triples_all_rank_28": checked,
        "kernel_basis_columns_zero_based": selected,
    }


# Rational outward intervals. No floating-point numbers enter the proof.
SCALE = 10**38


def add(*boxes):
    return sum(t[0] for t in boxes), sum(t[1] for t in boxes)


def times(a, box):
    l, h = box
    return (a*l, a*h) if a >= 0 else (a*h, a*l)


def linear(coef, boxes):
    return add(*(times(a, t) for a, t in zip(coef, boxes, strict=True)))


def atan_small(t):
    """Alternating Taylor sum of 64 terms and a one-sided remainder bound."""
    assert 0 <= t <= Q(1, 2)
    a, b = t.numerator, t.denominator
    num, den = SCALE*a, b
    lo = hi = 0
    for k in range(64):
        x = num // ((2*k+1)*den)
        if k % 2:
            lo, hi = lo-x-1, hi-x
        else:
            lo, hi = lo+x, hi+x+1
        num *= a*a
        den *= b*b
    hi += num // (129*den) + 1
    return Q(lo, SCALE), Q(hi, SCALE)


PI4 = add(atan_small(Q(1, 2)), atan_small(Q(1, 3)))
PI = times(4, PI4)


def atan01(x):
    assert 0 <= x <= 1
    if x <= Q(1, 2):
        return atan_small(x)
    return add(PI4, times(-1, atan_small((1-x)/(1+x))))


def acute(squared_tangent):
    if squared_tangent > 1:
        return add(times(2, PI4), times(-1, acute(1/squared_tangent)))
    k = isqrt(squared_tangent.numerator*SCALE**2 // squared_tangent.denominator)
    l, h = Q(k, SCALE), min(Q(1), Q(k+1, SCALE))
    assert l*l <= squared_tangent <= h*h
    return atan01(l)[0], atan01(h)[1]


def defects(X):
    K = {v: times(2, PI) for v in V}
    for face in FACES:
        n = orient(face, X)
        for i, v in enumerate(face):
            a, b = sub(X[face[i-1]], X[v]), sub(X[face[(i+1)%6]], X[v])
            z, d = cross(a, b), dot(a, b)
            assert dot(z, n) != 0
            angle = acute(dot(z, z)/(d*d)) if d else times(2, PI4)
            if d < 0:
                angle = add(PI, times(-1, angle))
            if dot(z, n) > 0:  # (previous-current) x (next-current) is positive at a reflex corner
                angle = add(times(2, PI), times(-1, angle))
            K[v] = add(K[v], times(-1, angle))
    l, h = add(*K.values())
    assert l <= 0 <= h and h-l < Q(1, 10**30)
    assert sum(lo > 0 for lo, hi in K.values()) == 6
    assert sum(hi < 0 for lo, hi in K.values()) == 8
    return [K[v] for v in V]


def bounds(box, digits=24):
    scale = 10**digits
    def show(n):
        whole, frac = divmod(abs(n), scale)
        return ('-' if n < 0 else '') + str(whole) + '.' + str(frac).zfill(digits)
    lo, hi = box
    assert lo <= hi
    out = [show((lo*scale)//1), show(-((-hi*scale)//1))]
    assert Q(out[0]) <= lo and Q(out[1]) >= hi
    return out


# Edge order is sorted lexicographically by the two sorted triple labels.
LAMBDA = (83054700, 35750970, 0, 46944630, 0, 46944630, 0, 83054700, 0,
          35750970, 0, 0, -162718380, -5283768, 1522345, -5283768, 17147403,
          -103408100, -92146080, 17147403, 1522345)


def minimax(A, B, K):
    """Certified minimum max-edge error, target R = -BK on 21 original edges."""
    w = LAMBDA
    assert len(w) == len(E) and all(dot(w, a) == 0 for a in transpose(A))
    norm = sum(map(abs, w))
    assert norm == 737680192 and sum(w) == 0
    dual = [-dot(w, b)/norm for b in transpose(B)]
    delta = linear(dual, K)
    assert Q('2.00802343659273') < delta[0] <= delta[1] < Q('2.00802343659276')

    # A matching primal solution. Use 15 independent columns of A and
    # set the other six rates to zero. On the active edges require
    # A p + sign(w) delta = -B K, and match the residuals on edges 2 and
    # 10 (0-based). The 16 unknowns are linear forms in the 14 defects.
    cols = rref(A)[1]
    signs = [(x > 0) - (x < 0) for x in w]
    U = [[a[k] for k in cols] + [s] for a, s in zip(A, signs)]
    augmented = [u + [-x for x in b] for u, b in zip(U, B)]
    system = [row for row, x in zip(augmented, w) if x]
    system.append(sub(augmented[2], augmented[10]))
    Z, pivots = rref(system)
    assert pivots == list(range(16))
    forms = [row[16:] for row in Z]
    assert forms[-1] == dual
    residuals = []
    for i, (row, b) in enumerate(zip(U, B)):
        coeff = [-x-dot(row[:-1], c) for x, c in zip(b, transpose(forms[:-1]))]
        box = linear(coeff, K)
        if w[i]:
            assert coeff == [signs[i]*q for q in dual]
        else:
            assert max(map(abs, box)) < Q(1871, 1000) < delta[0]
        residuals.append(box)
    target = [linear([-x for x in row], K) for row in B]
    tmax = max(max(map(abs, box)) for box in target)
    tmin = max(max(lo, -hi) for lo, hi in target)
    assert tmin > 0
    return {
        "convention": "d(log length_ij)/dt = -(K_i + K_j)/2",
        "edge_order": E,
        "lambda": w,
        "lambda_l1": norm,
        "plane_parameter_columns_zero_based": cols,
        "minimax_error_21_edges": bounds(delta),
        "target_linf": bounds((tmin, tmax)),
        "relative_minimax_error": bounds((delta[0]/tmax, delta[1]/tmin)),
        "residuals_target_minus_realized": list(map(bounds, residuals)),
    }


def main():
    if not __debug__:
        raise SystemExit("Run without -O: assertions are part of this certificate.")
    X, T = vertices_and_velocities()
    check_reference(X, T)
    A, B = derivatives(E, X, T)
    K = defects(X)
    ranks = rigidity(X, T, A, B)
    if sys.argv[1:] == ["--matrix"]:
        core = sorted(e for group in ranks["forced_diagonals"].values() for e in group)
        H = joined(*derivatives(E+core, X, T))
        writer = csv.writer(sys.stdout, lineterminator='\n')
        header = []
        for f, p in enumerate(PLANES):
            pivot = next(k for k in range(3) if p[k])
            header += [str(f)+":c"] + [str(f)+":"+x for k,x in enumerate("xyz") if k != pivot]
        writer.writerow(["pair"] + header + ["u:"+v for v in V])
        for pair, row in zip(E+core, H):
            writer.writerow(["-".join(pair)] + row)
        return
    if sys.argv[1:]:
        raise SystemExit("Usage: python flow.py [--matrix]")
    result = {
        "model": "scheme A, reference(2)",
        "vertices": {v: list(map(str, X[v])) for v in V},
        "defects_radians": dict(zip(V, map(bounds, K))),
        "rigidity": ranks,
        "edge_test": minimax(A, B, K),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
