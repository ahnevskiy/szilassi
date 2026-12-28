"""A rational example showing why the signs alone do not rule out
the linear stationary equations. The weights below are NOT actual K.
Derived from numerical optimization an auxiliary fit (2026122807,7), then fixed as rationals.
Run with standard Python from the szilassi root."""
from fractions import Fraction as F
import json
from pathlib import Path
from itertools import combinations
base=json.loads(Path("experiments/surfaces/models/szilassi.json").read_text("utf8"))
faces=list(base['faces'].values())
names="ABCDPQRSUTGEXY"
labels='124 145 235 256 012 045 023 056 034 016 135 246 136 346'.split()
ids={k:i for i,k in enumerate(labels)}
ref=[[0,0,1],[-3,0,-1],[0,-2,1],[-2,2,-3],[3,0,-1],[0,2,1],[2,-2,-3]]
fixed=[[2028575624,9894474735,1785425536],[-8232369246,-7668282529,-1148795245],[-9479558467,3184018102,0],
       [-5578248732,-9919015594,-1285544656],[6353543694,6174210367,1139840372],[10000000000,0,0],[-425338461,2102755191,0]]
D=10**10
def inv(x,y):
    norm=D*D+x*x+y*y
    return tuple(F(a,norm) for a in (2*x*D,2*y*D,D*D-x*x-y*y))
n=[inv(x,y) for x,y,d in fixed]
d=[F(d,D) for x,y,d in fixed]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def gauss(matrix):
    a=[[F(x) for x in r] for r in matrix]
    size=len(a[0])-1
    for j in range(size):
        p=next(i for i in range(j,len(a)) if a[i][j])
        a[j],a[p]=a[p],a[j]
        a[j]=[x/a[j][j] for x in a[j]]
        for i in range(len(a)):
            if i!=j and a[i][j]:
                a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[j])]
    assert all(not any(row) for row in a[size:])
    return [row[-1] for row in a[:size]]

assert all(dot(v,v)==1 for v in n)
verts={k:gauss([[*n[i],d[i]] for i in map(int,k)]) for k in labels}
refpts={k:tuple(map(F,v)) for k,v in base['vertices'].items()}
dref=[dot(v,refpts[faces[i][0]]) for i,v in enumerate(ref)]
for i in range(7):
    for k in labels:
        a=dot(ref[i],refpts[k])-dref[i]
        b=dot(n[i],verts[k])-d[i]
        assert (a*b>0 or a==b==0) and ((a==0)==(str(i) in k))
print('All 98 incidences and sides agree with the reference table')
# Independent direct extraction of the physical barycentric parameters of §15.
A,B,C,D=[verts[k] for k in labels[:4]]
def row(i):
    return [dot(n[i],pt)-d[i] for pt in (A,B,C,D)]
a,b,cc,e=row(0)
k,gamma,delta=b/a,-cc/a,-e/a
def q(i):
    _,_,c,d=row(i)
    return c/(c-d)
u,v=q(1),q(4)
aa,bb,_,dd=row(3)
l,m=-aa/dd,-bb/dd
aa,bb,cc,_=row(6)
I,j=-aa/cc,-bb/cc
def q_of(pt):
    r=gauss([[A[h],B[h],C[h],D[h],pt[h]] for h in range(3)]+[[1,1,1,1,1]])
    return r[3]/(r[2]+r[3])
r,s=q_of(verts["023"]),q_of(verts["056"])
assert min(k,gamma,delta,l,m,I,j)>0
assert 0<l/(l+I)<u<min(r,s)<=max(r,s)<v<m/(m+j)<1
print('Strict inequalities of §15 verified exactly')
def z(i,j):
    b=dot(n[i],n[j])
    return [(v-b*u)/(1+b) for u,v in zip(n[i],n[j])]
mat=[]
for i,cycle in enumerate(faces):
    M=[[F(0)]*15 for _ in range(3)]
    for s,t in zip(cycle,cycle[1:]+cycle[:1]):
        j=int(next(iter((set(s)&set(t))-{str(i)})))
        for k,r in enumerate(z(i,j)):
            M[k][ids[s]]+=r
            M[k][ids[t]]-=r
    mat.extend(M)
mat.append([1]*14+[0])
def coord(h,v=1):
    return [int(c==h) for c in names]+[v]
weights=gauss(mat+[coord("A",F(142523,100000)),coord("B",F(134557,100000))])
assert all(dot(row[:14],weights)==row[14] for row in mat)
assert all((q>0 if i<6 else q<0) and abs(q)<2 for i,q in enumerate(weights))
assert sum(weights)==0
A,B,C,D,P,Q,R,S,U,T,G,E,X,Y=map(abs,weights)
print('Linear stationarity, zero sum, six positive and eight negative weights verified')
print('Formal weights in units of pi',names,[round(float(q),6) for q in weights])
assert C>G and D>E
h=A+B+C+D-G-E-4
e=A+B-G-E-X-Y
print("h,e",float(h),float(e))
assert 0<h<min(C-G,D-E) and 0<e<1
assert R+S+T+U+X+Y==4+h+P+Q
assert sum(q*q for q in weights)>F(48,7)
print('All tests are exact, the weights are not assigned to actual angles')

assert 1+sum(dot(n[int(i)],n[int(j)]) for i,j in combinations("124",2))>0
assert A>1
print('The true 124 area is below pi, whereas the formal 124 weight exceeds pi')
