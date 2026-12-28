"""Verify every terminal configuration, treating stored IEEE doubles exactly.
The search decisions themselves are numerical. This does not certify their
convergence in the limit as the numerical tolerance tends to zero.
"""
from pathlib import Path
import math, json, itertools, sys
from fractions import Fraction as Q
from experiments.evolution.concentration import intersect
from paths import LABELS, group, PAIRS, interval_energy, dist2, show, require
from collections import Counter

root=Path(__file__).parent
grid=json.loads((root/'grid.json').read_text('utf8'))
rows=grid['rows']
require(len(rows)==144 and all('final' in v for v in rows),'missing run')
perms=group()
D=10**14
def floor_sqrt(q):
    return math.isqrt(q.numerator*D**2//q.denominator)
def dif(a,b):
    # Each entry here is a floor. A difference of two errors has norm <= 1/D.
    v=min(max(abs(a[i,j]-b[p[i],p[j]]) for i,j in PAIRS) for p in perms)
    return max(0,v-1),v+1
def check():
    stats=[];ds=[]
    for j,v in enumerate(rows):
        require(j==v['index'],'row order')
        planes=[tuple(map(Q,p)) for p in v['planes']]
        pts={i:intersect(planes,i) for i in LABELS}
        en,k=interval_energy(pts)
        require(max(abs(Q(v['final']['E'])-x) for x in en)<Q(1,10**10),'energy mismatch')
        require(max(abs(Q(v['K'][grid['labels'].index(i)])-x) for i in LABELS for x in k[i])<Q(1,10**10),'defect mismatch')
        ds.append({p:floor_sqrt(z) for p,z in dist2(pts).items()})
        order=sorted((ds[-1][i,j],i+j) for i,j in PAIRS if len(set(i)&set(j))==2)
        require(order[0][1] in ('012023','045056'),'shortest')
        require(order[0][0]>0,'edge length')
        stats.append(dict(index=j,energy=show(*en,11),shortest_d=order[0][0],shortest=order[0][1]))
        if (j+1)%24==0:print('checked',j+1,flush=True)
    require(len(grid['comparison'])==144,'pairs')
    pairs=[]
    for x in grid['comparison']:
        i,j=x['from'],x['to']
        lo,hi=dif(ds[i],ds[j])
        require(lo>27*D//1000,'gap between outcomes')
        require(lo/D-1e-10<x['d']<hi/D+1e-10,'distance mismatch')
        pairs.append([i,j,lo,hi])
    print('min,max pair distances',min(w[2] for w in pairs)/D,max(w[3] for w in pairs)/D)
    other={}
    for key,h in [('reverse',36),('paired',72),('angle',9),('start',1*3)]:
        rel=[]
        for i,v in enumerate(rows):
            j=i+h
            if j>=len(rows) or v['a']!=rows[j]['a']:continue
            if any(v[k]!=rows[j][k] and key!=k for k in ['paired','angle','reverse','start']):continue
            lo,hi=dif(ds[i],ds[j])
            rel.append([i,j,lo,hi])
        print(key,len(rel),min(w[2] for w in rel)/D,max(w[3] for w in rel)/D)
        other[key]=rel
    return dict(unit=D,rows=stats,pair_distance=pairs,controls=other)
if __name__=='__main__':
    data=check()
    if '--save' in sys.argv:(root/'grid-verified.json').write_text(json.dumps(data,indent=2)+'\n','utf8')
