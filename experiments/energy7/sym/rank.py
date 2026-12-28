"""Exact lower certificate for rank dK/dn at the reference model.
A nonzero minor over F_151 gives a nonzero algebraic minor over R.
Run with Python 3.11+ from the szilassi root.
"""
from symmetry import N,dot,cross,labels

p=151
roots={1:1,5:55,10:37,17:35}
assert all((r*r-a)%p==0 for a,r in roots.items())
n=[tuple(x*pow(roots[dot(v,v)],-1,p)%p for x in v) for v in N]

def determinant(a,b,c):
    return dot(a,cross(b,c))

def triple(s):
    return [int(i) for i in s]

def derivative(s):
    a,b,c=(n[i] for i in triple(s))
    D=determinant(a,b,c)%p
    S=(1+dot(a,b)+dot(a,c)+dot(b,c))%p
    den=(S*S+D*D)%p
    assert den
    # d(2 atan2(D,S)) along infinitesimal rotations of the row normals.
    row=[]
    for i in range(7):
        for v in [(1,0,0),(0,1,0),(0,0,1)]:
            dn=[(0,0,0)]*7
            dn[i]=cross(v,n[i])
            u,w,z=(dn[i] for i in triple(s))
            dD=determinant(u,b,c)+determinant(a,w,c)+determinant(a,b,z)
            dS=dot(u,b)+dot(u,c)+dot(a,w)+dot(w,c)+dot(a,z)+dot(b,z)
            row.append(2*(S*dD-D*dS)*pow(den,-1,p)%p)
    return row

def pivots(rows):
    x=[list(r) for r in rows]
    idx=list(range(len(rows)))
    base=[]
    for j in range(len(rows[0])):
        k=len(base)
        r=next((r for r in range(k,len(x)) if x[r][j]),None)
        if r is None:continue
        idx[k],idx[r]=idx[r],idx[k]
        x[k],x[r]=x[r],x[k]
        s=pow(x[k][j],-1,p)
        x[k]=[s*b%p for b in x[k]]
        for r in range(k+1,len(x)):
            q=x[r][j]
            x[r]=[(b-q*c)%p for b,c in zip(x[r],x[k])]
        base.append((idx[k],j))
    return base

rows=[derivative(s) for s in labels]
assert all(all(sum(row[j::3])%p==0 for j in range(3)) for row in rows)
rank=pivots(rows)
print('dK rank modulo',p,len(rank))
print('rows',[labels[i] for i,j in rank])
print('axes',[str(j//3)+'xyz'[j%3] for i,j in rank])
assert len(rank)==11

def detmod(x):
    result=1
    for j in range(len(x)):
        assert x[j][j]
        result=result*x[j][j]%p
        for i in range(j+1,len(x)):
            q=x[i][j]*pow(x[j][j],-1,p)
            x[i]=[(a-q*b)%p for a,b in zip(x[i],x[j])]
    return result
minor=detmod([[rows[i][j] for _,j in rank] for i,_ in rank])
print('minor modulo',p,minor)
assert minor
