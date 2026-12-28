"""Reconstruct the asymmetric models by exact plane intersections.
Run from the repository root with the checkout on PYTHONPATH, or use
verify_all.py to set up the paths. No third-party libraries.
"""
from pathlib import Path
import math, json, sys
from itertools import product
from fractions import Fraction as Q
from experiments.evolution.concentration import intersect
from paths import C, LABELS, EDGES, FACES, interval_energy, show, sub, square, cross, require, dist2, group, compare
ROOT=Path(__file__).parent
def planes(t,h1,h2,c=C):
    t,h1,h2,c=map(Q,(t,h1,h2,c))
    require(t>2*max(h1,h2) and min(h1,h2,c)>0,'domain')
    s=1/t; w=min(h1,h2);p1=1-2*h1*s;p2=1-2*h2*s
    return [tuple(map(Q,r)) for r in (
        (0,0,1+w*s*s,1),
        (1,0,-s*p1,-s*p1),
        (1,c*s,s*s,0),
        (0,-c,-1-s-w*s*s,-1),
        (-1,0,-s*p2,-s*p2),
        (-1,-c*s,s*s,0),
        (0,c,-1-s-w*s*s,-1)
    )]
def model(t,h1,h2,c=C):
    rows=planes(t,h1,h2,c)
    pts={i:intersect(rows,i) for i in LABELS}
    require(all(''.join(str(j) for j,(a,b,c0,d) in enumerate(rows) if a*x+b*y+c0*z==d)==i for i,(x,y,z) in pts.items()),"wrong incidence")
    return pts
def check():
    automorphisms=group()
    records=[]
    q=math.cos(3*math.pi/7); d=math.sin(3*math.pi/7)
    K=[3,3,4,4,0,0,-2,-2,-2,-2,0,0,-3,-3]
    for h1,h2 in product([Q(1,4),Q(1),Q(3),Q(9)],repeat=2):
        before=10000
        for t in (100,10000,1000000):
            pts=model(t,h1,h2)
            en,k=interval_energy(pts);ds=dist2(pts)
            require(en[1]<before,'sample monotonicity')
            before=en[0]
            rho=[math.sqrt(ds['136',i]) for i in ['135','246']]
            D2=max(square(sub(pts[i],pts[j])) for i,j in ds)
            ar=[]
            for face in FACES.values():
                normals=[cross(pts[face[i-1]],pts[j]) for i,j in enumerate(face)]
                ar.append(math.sqrt(square(tuple(map(sum,zip(*normals))))/D2**2)/2)
            err=max(abs(float(y)-z*2*math.pi/7) for i,z in zip(LABELS,K) for y in k[i])
            pred=(16*math.pi/7)*(6*(1+(h1+h2)/2)*q*d+float(C)-d)
            slope=t*(float(en[0])-48*math.pi**2/7)
            if t==10**6:
                require(err<5e-5,'defects')
                require(abs(rho[0]-1/(1+h1))<5e-5 and abs(rho[1]-1/(1+h2))<5e-5,'parameters')
                require(max(abs(x-(q*d if i in (2,5) else 0)) for i,x in enumerate(ar))<5e-5,'areas')
                require(abs(slope/pred-1)<1e-4,'derivative')
            records.append(dict(h1=str(h1),h2=str(h2),t=t,E=show(*en,11),max_dK=err,
                           fractions=rho,areas=ar,slope=slope,predicted_slope=pred))
    last=[v for v in records if v['t']==10**6]
    print('strict',len(records),'max errors at t=10^6',max(v['max_dK'] for v in last),
          max(abs(v['slope']/v['predicted_slope']-1) for v in last))
    print('h1=1/4,h2=9',last[3])
    return dict(c=str(C),labels=LABELS,rows=records)
if __name__=='__main__':
    data=check()
    if '--save' in sys.argv:(ROOT/'asym-samples.json').write_text(json.dumps(data,indent=2)+'\n','utf8')
