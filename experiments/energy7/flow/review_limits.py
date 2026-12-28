"""Independent numerical check of the asymmetric family in Note 42.
Usage from the repository root: python <path-to>/review_limits.py.
Optional argument: path to experiments/surfaces/models/szilassi.json.
Coordinates are obtained by solving the four barycentric equations over Q.
Angles are measured directly in the polygons. This is a check, not a proof.
"""
from pathlib import Path
from itertools import combinations
import json
import sys
import mpmath as mp
from sympy import Matrix, Rational as Q

mp.mp.dps = 120
model_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("experiments/surfaces/models/szilassi.json")
faces = json.loads(model_path.read_text(encoding="utf-8"))["faces"]
V = sorted({i for face in faces.values() for i in face})
pairs = list(combinations(V, 2))
target = dict(zip("124 145 235 256 012 045 023 056 034 016 135 246 136 346".split(),
                  [3,3,4,4,0,0,-2,-2,-2,-2,0,0,-3,-3]))


def real(t):
    return mp.mpf(int(t.p))/int(t.q)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return mp.matrix([a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3)])


def dist(table, i, j):
    return mp.norm(table[i]-table[j])


def sample(h1, h2, s):
    w = min(h1,h2)
    u, v = h1*s, 1-h2*s
    gamma = 1/(w*s**2)
    l = w*s**2/2
    m = l+s
    assert 0 < l/(l+m) < u < Q(1,2) < v < m/(l+m) < 1
    F = [[1,1,-gamma,-gamma], [0,0,-u,1-u], [0,1,0,0], [-l,-m,0,1],
         [0,0,-v,1-v], [1,0,0,0], [-m,-l,1,0]]
    X = {}
    c = mp.tan(3*mp.pi/7)
    for vertex in V:
        M = Matrix([F[int(k)] for k in vertex]+[[1,1,1,1]])
        a,b,i,j = M.inv()[:,3]
        X[vertex] = mp.matrix([real(s*(j-i)), real(s*(b-a)-(j-i))/c, real(a+b)])
    defects = {i: 2*mp.pi for i in V}
    for face in faces.values():
        n = sum((cross(X[i],X[j]) for i,j in zip(face,face[1:]+face[:1])),mp.matrix(3,1))
        for k,i in enumerate(face):
            a = X[face[k-1]]-X[i]
            b = X[face[(k+1)%6]]-X[i]
            t = cross(a,b)
            angle = mp.atan2(mp.norm(t),dot(a,b))
            if dot(t,n) > 0:
                angle = 2*mp.pi-angle
            defects[i] -= angle
    assert abs(sum(defects.values())) < mp.mpf('1e-80')
    energy = sum(x*x for x in defects.values())/(mp.pi**2)
    profile = max(abs(defects[i]/(2*mp.pi)-mp.mpf(target[i])/7) for i in V)
    C = mp.matrix([0, mp.cos(3*mp.pi/7), -mp.sin(3*mp.pi/7)])
    D = mp.matrix([0,-mp.cos(3*mp.pi/7), -mp.sin(3*mp.pi/7)])
    Y = {i:mp.matrix(3,1) for i in V}
    Y.update({"235":C, "256":D, "135":C*real(1/(1+h1)), "246":D*real(1/(1+h2))})
    diameter = max(dist(X,i,j) for i,j in pairs)
    error = max(abs(dist(X,i,j)/diameter - dist(Y,i,j)) for i,j in pairs)
    return energy-mp.mpf(48)/7, profile, error


for h1,h2 in [(Q(1),Q(1)),(Q(3),Q(1,2)),(Q(1,10),Q(10)),(Q(25),Q(1,25))]:
    errors = [sample(h1,h2,Q(1,10**p)) for p in (4,8,12)]
    assert all(0 < z < y < x for x,y,z in zip(*errors))
    assert max(errors[-1]) < mp.mpf("1e-8")
    print("h1,h2 =",h1,h2,"s=1e-12: energy, profile, matrix errors",*(mp.nstr(e,7) for e in errors[-1]))
