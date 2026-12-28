"""Verify the finite exclusion tree for scheme 12, series G. Standard library only.

Run python -B verify_m.py 12. The integer argument is the Hamming radius.
Each little-endian 16-bit word in the gzip stream is either a violated
relation number for a split, or 32768 + k followed by k relation numbers
for a leaf. No assumptions about the solver or about minimality are used.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import gzip
import json
import struct
import sys
import hashlib

HERE=Path(__file__).resolve().parent

def require(test,reason):
    if not test:raise ValueError(reason)

def determinant_sign(matrix):
    # Independent exact elimination, including sign changes from pivoting.
    m=[list(map(Fraction,row)) for row in matrix]
    sign=1
    for j in range(len(m)):
        i=next((k for k in range(j,len(m)) if m[k][j]),None)
        require(i is not None,"zero selected determinant")
        if i!=j:
            m[i],m[j]=m[j],m[i]
            sign=-sign
        if m[j][j]<0:sign=-sign
        for k in range(j+1,len(m)):
            r=m[k][j]/m[j][j]
            m[k]=[x-r*y for x,y in zip(m[k],m[j])]
    return sign

def build(spec):
    require(spec["scheme"]==12,"wrong scheme")
    planes=spec["planes"]+[[0,0,0,1]]
    require(len(planes)==16 and all(len(row)==4 and all(type(x)==int for x in row) for row in planes),"bad plane rows")
    vertices=[tuple(int(s,16) for s in w) for w in spec["word"].split()]
    require(len(vertices)==70 and len(set(vertices))==70 and
            set(vertices).issubset(set(combinations(range(15),3))),"bad vertex list")
    face_pairs=list(combinations(range(15),2))
    ends={pair:[next(iter(set(t)-set(pair))) for t in vertices
                if set(pair).issubset(t)] for pair in face_pairs}
    require(all(len(l)==2 for l in ends.values()),"bad endpoints")
    # Include the 70 normals and the determinants of all quadruples
    # containing a designated vertex, listed once in lexicographic order.
    keys=[(*v,15) for v in vertices]
    keys.extend(q for q in combinations(range(15),4)
                if any(v in vertices for v in combinations(q,3)))
    require(len(keys)==805 and keys==list(map(tuple,spec["keys"])),"bad determinant order")
    index={key:i for i,key in enumerate(keys)}
    s=[determinant_sign([planes[k] for k in key]) for key in keys]
    require(s==spec["initial"],"incorrect reference signs")
    def ordered(seq):
        inversions=sum(x>y for x,y in combinations(seq,2))
        return index[tuple(sorted(seq))],(-1)**inversions
    relations=[]
    # Enumerate signed 3-term relations using the ordered brackets,
    # including the parity of the permutation for each separate minor.
    for i,j in combinations(range(16),2):
        others=sorted(set(range(16))-{i,j})
        available={p:ordered((i,j,*p)) for p in combinations(others,2)
                   if tuple(sorted((i,j,*p))) in index}
        for a,b,c,d in combinations(others,4):
            pairs=((a,b),(c,d),(a,c),(b,d),(a,d),(b,c))
            if all(p in available for p in pairs):
                relations.append(tuple(available[p] for p in pairs))
    ngp=len(relations)
    require(ngp==2805,"bad Grassmann-Pluecker count")
    # For each missing triple, the sign at an endpoint is the sign of
    # h_k - n_k.x, or [i,j,m,k]/[i,j,m,E]. Two opposite endpoint signs
    # mean the plane k cuts the relative interior of side (i,j).
    cuts=[]
    for t in combinations(range(15),3):
        if t in vertices:continue
        row=[]
        for k in t:
            i,j=sorted(set(t)-{k})
            row.append(tuple(ordered((i,j,m,l)) for m in ends[i,j] for l in (k,15)))
        cuts.append(row)
    for u,v in combinations(range(3),2):
        relations.extend(row[u]+row[v] for row in cuts)
    require(len(relations)==3960,"bad relation count")
    def violated(i):
        require(0<=i<len(relations),"unknown relation")
        x=[s[k]*sign for k,sign in relations[i]]
        if i<ngp:
            return x[0]*x[1]==-x[2]*x[3]==x[4]*x[5]
        return x[0]*x[1]*x[2]*x[3]==-1 and x[4]*x[5]*x[6]*x[7]==-1
    bad=[i for i in range(len(relations)) if violated(i)]
    require(len(bad)==1 and bad[0]>=ngp,"expected exactly one initial crossing")
    return s,violated,[{k for k,_ in r} for r in relations]

def verify(spec,radius,payload):
    s,violated,support=build(spec)
    reader=iter(struct.iter_unpack("<H",payload))
    def take():
        try:return next(reader)[0]
        except StopIteration:raise ValueError("truncated tree")
    stats=dict(nodes=0,split=0,closed=0,packing=0)
    def visit(fixed,budget):
        require(budget>=0,"exceeded radius")
        stats["nodes"]+=1
        code=take()
        if code>=32768:
            # One frozen violated relation is impossible. Otherwise each
            # disjoint remaining support requires at least one new flip.
            size=code-32768
            used=set()
            for _ in range(size):
                i=take()
                require(violated(i),"leaf relation is satisfied")
                rem=support[i]-fixed
                if not rem:
                    require(size==1,"malformed closed leaf")
                    stats["closed"]+=1
                    return
                require(not rem.intersection(used),"packing overlaps")
                used.update(rem)
            require(size>budget,"insufficient packing")
            stats["packing"]+=1
            return
        require(violated(code),"split relation is satisfied")
        choices=sorted(support[code]-fixed)
        require(choices and budget>0,"invalid split")
        stats["split"]+=1
        # The children are indexed by the first flipped free sign, with
        # all earlier free signs in this support fixed at their old value.
        for i in choices:
            fixed=fixed|{i}
            s[i]=-s[i]
            visit(fixed,budget-1)
            s[i]=-s[i]
    visit(set(),radius)
    require(next(reader,None) is None,"trailing data")
    require(s==spec["initial"],"bad backtrack")
    return stats

if __name__=="__main__":
    radius=int(sys.argv[1]) if len(sys.argv)>1 else 12
    raw=(HERE/"m12.json").read_bytes()
    cert=(HERE/f"m12-r{radius}.bin.gz").read_bytes()
    result=verify(json.loads(raw),radius,gzip.decompress(cert))
    print(json.dumps(dict(radius=radius,spec_sha256=hashlib.sha256(raw).hexdigest(),
                          tree_sha256=hashlib.sha256(cert).hexdigest(),**result)))
