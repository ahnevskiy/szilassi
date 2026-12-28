"""branch 07.1/4/5. Exact geometry of the symmetric two-parameter paths.

Use the repository root on PYTHONPATH. Standard library only.
The exact limiting value of c is tan(3*pi/7). Finite examples use a rational
approximation to c stated explicitly. Angle enclosures use the repository's
rational square-root and arctangent intervals on original face corners.
"""
from fractions import Fraction as Q
from itertools import permutations, combinations
from pathlib import Path
import math, json, sys

from experiments.evolution.concentration import PI_LO, PI_HI, angle, square
from experiments.surfaces.verify import MODELS, verify, load, sub, dot, cross
from experiments.surfaces.verify import require

BASE = load(MODELS / "szilassi.json")
FACES = BASE["faces"]
LABELS = "124 145 235 256 012 045 023 056 034 016 135 246 136 346".split()
names = dict(zip("ABCDPQRSUTGEXY",LABELS,strict=True))
PAIRS = list(combinations(LABELS,2))
EDGES = [(i,j) for i,j in PAIRS if len(set(i) & set(j))==2]
C = Q("4.381286267534823")
def poly(x):
    y=x*x
    return y**3-21*y**2+35*y-7
def table(t,h,c=C):
    t,h,c=map(Q,(t,h,c))
    require(t>2*h>0 and c>0,"domain")
    s=1/t
    p=1-2*h*s
    L=1/(1+h*s*s)
    V=1/(1+s-h*s*s)
    W=h/(h+1-Q(3,2)*h*s)
    a={
        "124":(0,-s/c,1),
        "235":(-s/p,1/(p*c),0),
        "012":(-s*(1-L),(-L*s+1-L)/c,L),
        "023":(0,-s*L/c,L),
        "016":(-s*(1-L),s*L/c,L),
        "135":(-s*(1-W), (s*W+1-W)/c, W),
        "136":(-s*(1-V), 0,V),
    }
    for i,j in zip("124 235 012 023 016 135 136".split(),"145 256 045 056 034 246 346".split(),strict=True):
        x,y,z=a[i]
        a[j]=(-x,-y,z)
    return {i:tuple(map(Q,a[i])) for i in LABELS}

def incidence(pts,t,h,c):
    s=1/Q(t)
    h,c=map(Q,(h,c))
    p=1-2*h*s
    for i,(x,y,z) in pts.items():
        a=(z-(x/s**2+c*y/s))/2
        b=z-a
        g=(1-z-p*x/s)/2
        d=1-z-g
        require(min(a,b,g,d)>=0,"outside tetrahedron")
        u=h*s
        l=h*s**2/2
        m=l+p*s
        eq=[z-(1-z)/h/s**2,d-u*(1-z),b,d-l*a-m*b,d-(1-u)*(1-z),a,g-m*a-l*b]
        require(''.join(str(j) for j,v in enumerate(eq) if not v)==i,"incidence "+i)
    return True

def interval_energy(pts):
    report=verify(dict(vertices={k:list(map(str,v)) for k,v in pts.items()},faces=FACES),mode="strict",validation_only=True)
    require(report["genus"]==1,"genus")
    K={i:(2*PI_LO,2*PI_HI) for i in LABELS}
    for face in FACES.values():
        u=[pts[i] for i in face]
        n=tuple(map(sum,zip(*(cross(u[j-1],u[j]) for j in range(6)))))
        for j,i in enumerate(face):
            left=sub(u[j-1],u[j])
            right=sub(u[(j+1)%6],u[j])
            det=dot(cross(left,right),n)
            require(det!=0,"flat corner")
            a,b=angle(left,right)
            if det>0:
                a,b=2*PI_LO-b,2*PI_HI-a
            K[i]=(K[i][0]-b,K[i][1]-a)
    require(sum(v[0] for v in K.values())<=0<=sum(v[1] for v in K.values()),"Gauss-Bonnet")
    require(all(v[0]>0 if i in LABELS[:6] else v[1]<0 for i,v in K.items()),"sign unresolved")
    return (sum(min(a*a,b*b) for a,b in K.values()),sum(max(a*a,b*b) for a,b in K.values())),K

def group():
    perms=[]
    for p in permutations("0123456"):
        q={i:"".join(sorted(p[int(j)] for j in i)) for i in LABELS}
        if set(q.values())==set(LABELS):perms.append(q)
    require(len(perms)==42,"automorphisms")
    return perms

def dist2(pts):
    sq={(i,j):square(sub(pts[i],pts[j])) for i,j in PAIRS}
    D2=max(sq.values())
    return {(i,j):sq.get((i,j),sq.get((j,i)))/D2 for i in LABELS for j in LABELS if i!=j}
def compare(a,b,g):
    # Display only, using floats after exact normalization.
    return min(max(abs(math.sqrt(a[i,j])-math.sqrt(b[p[i],p[j]])) for i,j in PAIRS) for p in g)
def show(lo,hi,n):
    b=10**n
    def fmt(x):
        return ('-' if x<0 else '')+str(abs(x)//b)+'.'+str(abs(x)%b).zfill(n)
    return [fmt(math.floor(lo*b)),fmt(math.ceil(hi*b))]
def check():
    require(poly(C-Q(1,10**14))<0<poly(C+Q(1,10**14)),"tan root interval")
    g=group()
    records=[]
    last={}
    for t in (10,30,100,1000,10000,1000000):
        pair=[]
        for h in (1,3):
            pts=table(t,h)
            incidence(pts,t,h,C)
            en,k=interval_energy(pts)
            d=dist2(pts)
            pair.append(d)
            require(en[1]<last.get(h,10000),"sample monotonicity")
            last[h]=en[0]
            ls=min(d[i,j] for i,j in EDGES)
            shortest=[i+'-'+j for i,j in EDGES if d[i,j]==ls]
            rec=dict(t=t,h=h,E=show(*en,12),K={i:show(*v,11) for i,v in k.items()},
                normalized_shortest=math.sqrt(ls),shortest=shortest)
            if t>=1000:
                require(set(shortest)=={'023-034','056-016'},'shortest edges')
            records.append(rec)
        gap=compare(*pair,g)
        records[-1]['distance_from_h1']=gap
        print(t,records[-2]['E'],records[-1]['E'],'d',round(gap,9))
    return dict(c=str(C),model="07.4-5, symmetric paths",records=records)
if __name__=='__main__':
    data=check()
    if '--save' in sys.argv:
        Path(__file__).with_name('path-samples.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
