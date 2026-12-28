"""Projection of the vertex-scaled metric rate on the original 21 edges.
All linear algebra is rational. Curvature and radicals are enclosed outward.
Run with Python 3.12 without -O from any directory. No external packages.
"""
from fractions import Fraction as Q
from itertools import product
import json
from math import isqrt
from flow import (
    E, V, PLANES, FACES, SCALE, LAMBDA, add, bounds, check_reference, cross, defects,
    derivatives, dot, kernel, linear, minimax, orient, rank, rref, sub, times,
    transpose, triangulations, vertices_and_velocities,
)

if not __debug__:
    raise SystemExit("Run without -O.")


def mul(a,b):
    v = [x*y for x in a for y in b]
    return min(v), max(v)


def sqrt_floor(x):
    x = Q(x)
    n = isqrt(x.numerator*SCALE**2//x.denominator)
    assert Q(n,SCALE)**2 <= x < Q(n+1,SCALE)**2
    return n


def sqrt_box(box):
    lo, hi = box
    return Q(sqrt_floor(lo),SCALE), Q(sqrt_floor(hi)+1,SCALE)


def mm(M,N):
    C = transpose(N)
    return [[dot(row,col) for col in C] for row in M]


def solve(H, rhs):
    n = len(H)
    assert all(len(row) == n for row in H)
    M, pivots = rref([list(a)+list(b) for a,b in zip(H,rhs,strict=True)])
    assert pivots == list(range(n))
    solution = [row[n:] for row in M]
    assert mm(H, solution) == rhs
    return solution


def l2_projection(A, R):
    left = transpose(A)
    out = solve(mm(left,A), mm(left,R))
    err = [sub(r,b) for r,b in zip(R,mm(A,out))]
    assert not any(any(row) for row in mm(left,err))
    return out


def turn_permutation():
    def perm(v):
        return ''.join(sorted(str((int(f)+2)%6+1) if f != '0' else '0' for f in v))
    X,_ = vertices_and_velocities()
    for i, (x,y,z) in X.items():
        assert X[perm(i)] == (-x,-y,z)
    for face in FACES:
        next_face = [perm(i) for i in face]
        assert any(next_face == f[k:]+f[:k] for f in FACES for k in range(6))
    return [E.index(tuple(sorted((perm(i),perm(j))))) for i,j in E]


def linf_projection(A, R):
    active = [i for i,w in enumerate(LAMBDA) if w]
    A0 = [A[i] for i in active]
    assert len(active) == 15 and rank(A0) == 14
    w = LAMBDA
    norm = sum(map(abs,w))
    delta = [dot(w,c)/norm for c in transpose(R)]
    rhs = [list(sub(R[i],[((w[i]>0)-(w[i]<0))*q for q in delta])) for i in active]
    # One extra condition selects the minimizer used in flow.py.
    # Instead of a singular system choose 14 independent active rows.
    rows = rref(transpose(A0))[1]
    lhs = [A0[i] for i in rows] + [list(sub(A[2],A[10]))]
    rhs0 = [rhs[i] for i in rows] + [list(sub(R[2],R[10]))]
    solution = solve(lhs,rhs0)
    assert mm(A0,solution) == rhs
    # Every minimizer has the same 15 active edge rates. The remaining
    # edge-rate freedom is one-dimensional and odd under the half-turn.
    [z] = kernel(A0)
    dz = [dot(row,z) for row in A]
    perm = turn_permutation()
    assert any(dz) and all(t == -dz[j] for t,j in zip(dz,perm))
    return solution


def curvature_rows(X,T,cols):
    """Terms of dK_v in the basis of reciprocal normal lengths."""
    out = {v:[] for v in V}
    for f,face in enumerate(FACES):
        n = PLANES[f][:3]
        if dot(n,orient(face,X)) < 0:
            n = tuple(-x for x in n)
        nn = dot(n,n)
        for k,v in enumerate(face):
            i,j = face[k-1],face[(k+1)%6]
            a,b = sub(X[i],X[v]),sub(X[j],X[v])
            aa, bb, ab = dot(a,a),dot(b,b),dot(a,b)
            zn = dot(cross(a,b),n)
            assert zn
            coeff = []
            for t in cols:
                da,db = sub(T[i][t],T[v][t]),sub(T[j][t],T[v][t])
                # Rate of the signed turn from incoming to outgoing edge.
                q = dot(n,cross(b,db))/bb - dot(n,cross(a,da))/aa
                # Independent rational check by differentiating cos(alpha).
                ddot = dot(da,b)+dot(a,db)
                frac = dot(a,da)/aa+dot(b,db)/bb
                assert q == -nn*(ddot-ab*frac)/zn
                coeff.append(q)
            out[v].append((nn,coeff))
    assert all(len(out[v]) == 3 for v in V)
    return out


def norm2(boxes):
    squares = []
    for lo,hi in boxes:
        squares.append((0 if lo <= 0 <= hi else min(lo*lo, hi*hi), max(lo*lo, hi*hi)))
    return sqrt_box(add(*squares))


def intrinsic(X, K):
    """Unprojected dE/dt for every legal triangulation of all seven faces."""
    at = dict(zip(V,K))
    per_face = []
    for face in FACES:
        n = orient(face,X)
        options = []
        for triangles in triangulations(face):
            if not all(dot(cross(sub(X[b],X[a]),sub(X[c],X[a])),n)>0 for a,b,c in triangles):
                continue
            terms = []
            for triangle in triangles:
                for k,v in enumerate(triangle):
                    i,j = triangle[k-1],triangle[(k+1)%3]
                    a,b = sub(X[i],X[v]),sub(X[j],X[v])
                    z = cross(a,b)
                    cot = times(dot(a,b),sqrt_box((1/dot(z,z),1/dot(z,z))))
                    diff = add(at[i],times(-1,at[j]))
                    terms.append(mul(cot,mul(diff,diff)))
            options.append(times(-1,add(*terms)))
        per_face.append(options)
    slopes = [add(*choice) for choice in product(*per_face)]
    assert len(slopes)==224 and all(hi<0 for lo,hi in slopes)
    return {
        "legal_triangulations":len(slopes),
        "minimum_energy_derivative":bounds((min(lo for lo,hi in slopes),min(hi for lo,hi in slopes))),
        "maximum_energy_derivative":bounds((max(lo for lo,hi in slopes),max(hi for lo,hi in slopes))),
    }


def evaluate(A, R, K, C, projection, cols):
    rates = mm(A,projection)
    target = [linear(row,K) for row in R]
    errors = [linear(sub(r,a),K) for r,a in zip(R,rates)]
    dK = []
    for v in V:
        terms = []
        for nn,row in C[v]:
            coefs = mm([row],projection)[0]
            box = linear(coefs,K)
            scale = sqrt_box((Q(1,nn),Q(1,nn)))
            terms.append(mul(box,scale))
        dK.append(add(*terms))
    total = add(*dK)
    assert total[0] <= 0 <= total[1]
    derivative = times(2,add(*(mul(a,b) for a,b in zip(K,dK))))
    loss = norm2(errors)
    required = norm2(target)
    relative = (loss[0]/required[1], loss[1]/required[0])
    maxerr = (max(max(lo,-hi,0) for lo,hi in errors), max(max(abs(lo),abs(hi)) for lo,hi in errors))
    assert derivative[1]-derivative[0] < Q(1,10**24)
    assert not (derivative[0] <= 0 <= derivative[1])
    coefficients = [("0","0") for _ in range(21)]
    for j,row in zip(cols,projection):
        coefficients[j] = bounds(linear(row,K))
    return {
        "energy_derivative": bounds(derivative),
        "defect_derivative": dict(zip(V,map(bounds,dK))),
        "plane_rates_c_minus_normal": coefficients,
        "realized_log_rates": [bounds(linear(row,K)) for row in rates],
        "target_l2": bounds(required),
        "error_l2": bounds(loss),
        "relative_error_l2": bounds(relative),
        "error_linf": bounds(maxerr),
    }


def main():
    X,T = vertices_and_velocities()
    check_reference(X,T)
    K = defects(X)
    A,B = derivatives(E,X,T)
    R = [[-x for x in b] for b in B]
    minimax(A,B,K)
    cols = rref(A)[1]
    A0 = [[row[i] for i in cols] for row in A]
    C = curvature_rows(X,T,cols)
    assert len(cols)==15 and rank(A0)==15
    results = {
        "edge_order": E,
        "convention": "d(log length_ij)/dt = -(K_i+K_j)/2 on 21 original edges",
        "intrinsic_including_diagonals": intrinsic(X,K),
        "projection_l2": evaluate(A0,R,K,C,l2_projection(A0,R),cols),
        "projection_linf": evaluate(A0,R,K,C,linf_projection(A0,R),cols),
    }
    print(json.dumps(results,indent=2))


if __name__ == "__main__":
    main()
