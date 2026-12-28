from fractions import Fraction as F
import json,itertools,math
from pathlib import Path
src=Path('experiments/surfaces/models/szilassi.json')
d=json.loads(src.read_text())
V={s:tuple(map(F,v)) for s,v in d['vertices'].items()}
faces=[d['faces'][str(i)] for i in range(7)]
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def cross(x,y):return tuple(x[i-2]*y[i-1]-x[i-1]*y[i-2] for i in range(3))
def sub(x,y):return tuple(u-v for u,v in zip(x,y))
def vec(f,i):return sub(V[f[i%6]],V[f[(i-1)%6]])
def sign(x):return (x>0)-(x<0)
N=[tuple(sum(cross(V[f[i-1]],V[f[i]])[j] for i in range(6)) for j in range(3)) for f in faces]
names='ABCDPQRSUTGEXY'
labels='124 145 235 256 012 045 023 056 034 016 135 246 136 346'.split()
name=dict(zip(labels,names))
reflex={}
for j,f in enumerate(faces):
 for i,v in enumerate(f):
  if dot(N[j],cross(vec(f,i),vec(f,i+1)))<0:reflex[v]=str(j)
def primitive(x):
 a=math.lcm(*(u.denominator for u in x));b=[int(u*a) for u in x];g=math.gcd(*b)
 return tuple(u//g for u in b)
N=[primitive(v) for v in N]
def det3(i,j,k):return sign(dot(N[i],cross(N[j],N[k])))
comb=list(itertools.combinations(range(7),3))
pairs=list(itertools.combinations(range(7),2))
def edge(i,j):
 a,b=[v for v in labels if str(i) in v and str(j) in v]
 return (a,b,sign(dot(cross(N[i],N[j]),sub(V[b],V[a]))))
edges=[edge(i,j) for i,j in pairs]
def event(v):
 res=[]
 for m,(a,b,s) in enumerate(edges):
  if v==a or v==b:res.append((m,s*(1 if v==a else -1)*(-1 if v in reflex and reflex[v] not in ''.join(map(str,pairs[m])) else 1)))
 return res
events=[event(v) for v in labels]
if __name__=='__main__':
 print(N)
 for name0,v,e in zip(names,labels,events):
  print(name0,v,reflex.get(v,'-'),' '.join(('+' if s>0 else '-')+''.join(map(str,pairs[i])) for i,s in e),'det',det3(*map(int,v)))
 print(' '.join(('+' if det3(*t)>0 else '-' if det3(*t)<0 else '0')+''.join(map(str,t)) for t in comb))
