"""Exact independent checks for branch 07.2.
Run from the szilassi root with Python 3.11+ (stdlib only).
"""
from fractions import Fraction as Q
from itertools import permutations, combinations
from pathlib import Path
import json

root = Path.cwd()
model = json.loads((root / "experiments" / "surfaces" / "models" / "szilassi.json").read_text("utf8"))
points = {s: tuple(map(Q, xx)) for s,xx in model["vertices"].items()}
faces = model["faces"]
name = dict(zip("ABCDPQRSUTGEXY","124 145 235 256 012 045 023 056 034 016 135 246 136 346".split()))
labels = tuple(name.values())
hull, pos = set(labels[:4]), set(labels[:6])
assert set(labels) == set(points)
identity = "0123456"
tau = "0456123"

def perm(p,s):
    return "".join(sorted(p[int(k)] for k in s))

def orbit(p,group):
    return {perm(p,s) for s in group}

def diff(x,y):
    return tuple(a-b for a,b in zip(x,y))

def cross(u,v):
    a,b,c=u
    d,e,f=v
    return (b*f-c*e,c*d-a*f,a*e-b*d)

def dot(u,v):
    return sum(a*b for a,b in zip(u,v))

def norm2(x):
    return dot(x,x)

def face_profile(x):
    marked = set()
    for i, cycle in faces.items():
        edges = [diff(x[b],x[a]) for a,b in zip(cycle,cycle[1:]+cycle[:1])]
        turns = [cross(edges[j-1],v) for j,v in enumerate(edges)]
        normal = tuple(map(sum,zip(*(cross(x[a],e) for a,e in zip(cycle,edges)))))
        for s,t in zip(cycle,turns):
            assert dot(normal,t)
            if dot(normal,t)<0:
                marked.add((i,s))
    return marked

def symmetries(x):
    def d(a,b):
        return norm2(diff(x[a],x[b]))
    return [p for p in automorphisms if all(d(a,b)==d(perm(p,a),perm(p,b)) for a,b in combinations(labels,2))]

automorphisms = ["".join(p) for p in permutations(identity) if orbit(p,labels)==set(labels)]
reflex = face_profile(points)
assert set(labels)-{s for i,s in reflex} == pos
profile = {i:sum(j==i for j,s in reflex) for i in faces}
stabilizers = {}
for k,test in [
    ('all', lambda p: True),
    ('hull', lambda p: orbit(p,hull)==hull),
    ('defect signs',lambda p: orbit(p,pos)==pos),
    ('reflex profile',lambda p: all(profile[i]==profile[p[int(i)]] for i in faces)),
    ('reflex corners',lambda p: {(p[int(i)],perm(p,s)) for i,s in reflex}==reflex)]:
    group = [p for p in automorphisms if test(p)]
    stabilizers[k]=group
    print(k,len(group),group if len(group)<8 else '')
print('reference',symmetries(points), 'profile', profile)
assert len(automorphisms)==42
assert stabilizers["hull"]==[identity,tau]
assert symmetries(points)==[identity,tau]

assert all(stabilizers[k]==[identity,tau] for k in stabilizers if k!='all')
assert [len(pos & set(cycle)) for cycle in faces.values()]==[2,3,4,1,3,4,1]

N=[(0,0,1),(-3,0,-1),(0,-2,1),(-2,2,-3),(3,0,-1),(0,2,1),(2,-2,-3)]
D=[dot(N[j],points[faces[str(j)][0]]) for j in range(7)]
def intersection(i,j,k,d):
    a,b,c = cross(N[j],N[k]),cross(N[k],N[i]),cross(N[i],N[j])
    det = dot(N[i],a)
    return tuple((d[i]*x+d[j]*y+d[k]*z)/det for x,y,z in zip(a,b,c))
def geometry(t):
    d=D.copy()
    d[1]+=Q(t)
    v={s:intersection(*map(int,s),d) for s in labels}
    signs={(s,k):dot(q,N[k])-d[k] for s,q in v.items() for k in range(7) if str(k) not in s}
    return v,signs
v,side=geometry(0)
assert v==points and all(side.values())
_,side1=geometry(1)
roots=[-c/(side1[k]-c) for k,c in side.items() if side1[k]!=c]
lo=max(r for r in roots if r<0)
hi=min(r for r in roots if r>0)
print('maximal open interval of d1 moves',lo,hi,'reference d1',D[1])
for t in (lo/2,hi/2):
    modified,sides=geometry(t)
    assert all(v*sides[k]>0 for k,v in side.items())
    assert symmetries(modified)==[identity]
    assert face_profile(modified)==reflex
    for cycle in faces.values():
        for i,j in zip(cycle,cycle[1:]+cycle[:1]):
            e,f=diff(points[i],points[j]),diff(modified[i],modified[j])
            assert not any(cross(e,f)) and dot(e,f)>0
    print('d1 shift',t,'automorphisms of metric',symmetries(modified),'all 42 directed sides unchanged up to positive scaling')
print('OK')

# Exact distance on the entire triangle of limiting matrices.
mobile={name[k] for k in "CDGE"}
outer={name[k] for k in "CD"}
candidates=[p for p in automorphisms if orbit(p,outer)<=mobile and outer<=orbit(p,mobile)]
print("all possible relabellings at distance < 1",candidates)
assert candidates==[identity,tau]
