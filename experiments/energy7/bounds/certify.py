"""Independent finite check of (8) in Note 41. Pure integer arithmetic.

The coordinates differ from the first implementation. In units D,
    m = 1-X-Y, X,Y=(1-m)/2 +- x
    a,U=(1+m)/4 + h +- d, T,b=(1+m)/4 - h +- j.
Every sine value is enclosed in units L. No intermediate divisions in
ratios of sine products. Requires Python 3.9 or later.
"""
from functools import lru_cache
from math import isqrt

D=21*2048
L=10**7
def ceil(x,y):
    return -(-x//y)

@lru_cache(None)
def sine(i):
    # x=157/50*i/D <= pi*i/D <= x+i/(350 D), i/D in [0,1/2].
    # sin(x) >= x-x^3/6+x^5/120-x^7/5040 and sin(pi*i/D) >= sin(x).
    # sin(pi*i/D) <= sin(x)+i/(350 D) <= x-x^3/6+x^5/120+i/(350 D).
    assert 0<=2*i<=D
    a=157*i
    b=50*D
    p=120*b**4-20*a*a*b*b+a**4
    low=L*a*(42*b*b*p-a**6)//(5040*b**7)
    high=ceil(L*a*p,120*b**5)+ceil(L*i,350*D)
    return low,min(L,high)

def sn(l,h):
    assert 0<l<=h<D
    return sine(min(l,D-h))[0],sine(min(h,D-l,D//2))[1]

def sq(lo,hi,center=0):
    return max(0,lo-center,center-hi)**2

def check(q):
    (m0,m1),(x0,x1),(h0,h1),(d0,d1),(j0,j1)=q
    v=8*(sq(x0,x1)+sq(d0,d1)+sq(j0,j1))+16*sq(h0,h1)
    r=4*D*D//21-3*sq(m0,m1,D//3)-v
    if r<=0:
        return 0
    # r encloses 4 D^2 * (1/21 - V) from above.
    # delta encloses D sqrt(m^2-r_real) from below.
    delta=isqrt(7*sq(m0,m1,D//7)+v)//2
    mu=min(m1-delta,ceil(r,4*(m0+delta)))
    assert mu>0
    t0,t1=(D+m0)//4,ceil(D+m1,4)
    n0,n1=(D-m1)//2,ceil(D-m0,2)
    a0,a1=t0+h0+d0,t1+h1+d1
    u0,u1=t0+h0-d1,t1+h1-d0
    T0,T1=t0-h1+j0,t1-h0+j1
    b0,b1=t0-h1-j1,t1-h0-j0
    X0,X1=n0+x0,n1+x1
    Y0,Y1=n0-x1,n1-x0
    au0,au1=2*(t0+h0),2*(t1+h1)

    # Clip only to coarse universal consequences of V<1/21.
    # Sums of one and two coordinates lie within [0.13,0.54], [0.41,0.92].
    def single(l,h):
        return max(l,13*D//100),min(h,ceil(54*D,100))
    def pair(l,h):
        return max(l,41*D//100),min(h,ceil(92*D,100))
    a0,a1=single(a0,a1)
    u0,u1=single(u0,u1)
    T0,T1=single(T0,T1)
    b0,b1=single(b0,b1)
    X0,X1=single(X0,X1)
    Y0,Y1=single(Y0,Y1)
    au0,au1=pair(au0,au1)
    if a0>a1 or u0>u1 or T0>T1 or b0>b1 or X0>X1 or Y0>Y1 or au0>au1:
        return 0

    # C must be smaller than num/den=min(8a/(9mu), 2/(9p)),
    # p upper-bounds r_real/(2a) in units D.
    p=ceil(r,8*a0)
    num,den=(2*D,9*p) if D*mu<4*a0*p else (8*a0,9*mu)
    sa0,sa1=sn(a0,a1)
    su=sn(u0,u1)[1]
    sb=sn(b0,b1)[1]
    st=sn(T0,T1)[1]
    sx=sn(X0,X1)[1]
    sau=sn(au0,au1)[0]
    sm=sn(m0,m1)[1]
    sr=sn(a0,min(a1+p,ceil(54*D,100)))[0]
    delta_chi=min(ceil(27*D,100),max(abs(x0+d0+j0),abs(x1+d1+j1)))
    co=sine(D//2-delta_chi)[0]

    for mode in (0,1):
        if mode==0: # s=chi, ell=X, ell'=Y, s-R=T+X-(R-a).
            sl=sn(X0,X1)[0]
            sj=sn(Y0,Y1)[0]
            z0,z1=pair(T0+X0,T1+X1)
            if z0>z1:
                return 0
            sr2=sn(z0-p,z1)[0]
        else: # s=1, ell=1-a-T, ell'=1-U-b, sin(s-R)=sin R.
            A0,A1=pair(2*t0+d0+j0,2*t1+d1+j1)
            B0,B1=pair(2*t0-d1-j1,2*t1-d0-j0)
            if A0>A1 or B0>B1:
                return 0
            sl=sn(A0,A1)[0]
            sj=sn(B0,B1)[0]
            sr2=sr
        if den*L*sx*su*sm>=num*sl*sj*sau*sr:
            return 2
        n=L*(sa1*sb*sl+su*st*sj)-co*sau*sl*sj
        if den*sx*n>=num*sa0*sau*sr2*sl*sj:
            return 2
    return 1

def certify(weights=(5,4,7,5,4)):
    full=((-D//6,D//6),)
    box=((D//13,3*D//5),)+full+((-D//8,D//8),)+full*2
    pending=[(box,0)]
    counts=[0,0,0]
    depth=0
    while pending:
        q,l=pending.pop()
        depth=max(l,depth)
        k=check(q)
        counts[k]+=1
        if k<2:
            continue
        i=max(range(5),key=lambda j:(q[j][1]-q[j][0])*weights[j])
        lo,hi=q[i]
        mid=(lo+hi)//2
        if not lo<mid<hi:
            raise RuntimeError(q)
        for part in ((lo,mid),(mid,hi)):
            pending.append((q[:i]+(part,)+q[i+1:],l+1))
    print("outside, certified, splits, max depth:",*counts,depth)

if __name__=="__main__":
    certify()
