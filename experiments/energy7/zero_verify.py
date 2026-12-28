from pathlib import Path
from fractions import Fraction as Q
import json,sys,math,itertools
from experiments.evolution.concentration import intersect
from paths import LABELS,PAIRS,group,interval_energy,dist2,show,require,square,dot
root=Path(__file__).parent
grid=json.loads((root/'zero.json').read_text('utf8'))
D=10**14
perms=group()
def floor_sqrt(z):return math.isqrt(z.numerator*D**2//z.denominator)
def diff(a,b):
    v=min(max(abs(a[i,j]-b[p[i],p[j]]) for i,j in PAIRS) for p in perms)
    return max(0,v-1),v+1
def check():
    stats=[];ds=[];gaps=[]
    for i,v in enumerate(grid['rows']):
        require(v['index']==i and v['minimum']==math.ulp(0.) and v['scale']==0,'trace')
        require(v['cuts']==1069 and v['trials']==1069+len(v['trace']),'cuts')
        k=v['trace'][-1][0];require(k<1000,'long tail')
        planes=[tuple(map(Q,p)) for p in v['planes']]
        cos2=max(dot(a[:3],b[:3])**2/(square(a[:3])*square(b[:3])) for a,b in itertools.combinations(planes,2))
        require(cos2<Q(99995,100000)**2,'nearly parallel normals')
        pts={label:intersect(planes,label) for label in LABELS}
        en,K=interval_energy(pts)
        require(en[0]>90,'energy lower bound')
        require(max(abs(Q(v['final']['E'])-x) for x in en)<Q(1,10**10),'energy mismatch')
        ds.append({p:floor_sqrt(z) for p,z in dist2(pts).items()})
        drift=max(abs(ds[i][p]/D-z) for p,z in zip(itertools.combinations(grid['labels'],2),v['base']['dist']))
        stats.append(dict(index=i,a=v['a'],eps=v['eps'],E=show(*en,11),last=v['trace'][-1][1],after=1069-k,
                          min_normal_chord=math.sqrt(2-2*math.sqrt(float(cos2))),raw_drift=drift))
    require(len(ds)==18,'missing runs')
    for i,j in itertools.combinations(range(len(ds)),2):
        a,b=stats[i],stats[j]
        if a['eps']==b['eps'] or a['a']==b['a']:
            lo,hi=diff(ds[i],ds[j])
            if a['eps']==b['eps']:require(lo*20>D,'unexpected coalescence')
            gaps.append((i,j,lo,hi))
    print('original',stats[:3],gaps[:3])
    print('worst drift',max(v['raw_drift'] for v in stats),'min chord',min(v['min_normal_chord'] for v in stats))
    print('across starts',[(i,j,v/D) for i,j,v,w in gaps if stats[i]['eps']==stats[j]['eps']])
    print('same starts max',max(w for i,j,v,w in gaps if stats[i]['a']==stats[j]['a'])/D)
    return dict(unit=D,rows=stats,gaps=gaps)
if __name__=='__main__':
    data=check()
    if '--save' in sys.argv:(root/'zero-verified.json').write_text(json.dumps(data,indent=2)+'\n','utf8')
