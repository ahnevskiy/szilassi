"""Independent arithmetic checks of §5 in Note 41.
Run from any directory with Python 3.12. All arithmetic uses Python integers.
No Go binaries, inputs, generated tables, sampled models, or external modules.
"""
from functools import lru_cache
from fractions import Fraction
from math import isqrt
import sys

if not __debug__:
    raise SystemExit("Do not disable assertions.")

# A different sine enclosure: successive powers divided by (2k+1)!
D = 10**24
PI = 3141592653589793238462643


def atan(t, n):
    return sum(Fraction((-1)**k, (2*k+1)*t**(2*k+1)) for k in range(n))


assert PI < 4*D*(atan(2, 48)+atan(3, 48)) < 4*D*(atan(2, 49)+atan(3, 49)) < PI+1


def ceil(x, y):
    return -((-x)//y)


def sine(i, n):
    assert 0 <= 2*i <= n
    a, b = PI*i//n, ceil((PI+1)*i, n)
    l, h = a, b
    low, high = l, h
    for k in range(1, 15):
        den = D*D*(2*k)*(2*k+1)
        l = l*a*a//den
        h = ceil(h*b*b, den)
        if k % 2:
            low -= h
            high -= l
        else:
            if k != 14:
                low += l
            high += h
    return max(0, low), min(D, high)


def go_table():
    # A direct reimplementation only for testing every Go table entry.
    n, s = 21*32768, 10**8
    smallest = s
    assert 314159265*D < s*PI < s*(PI+1) < 314159266*D
    for i in range(n//2+1):
        x, y = 314159265*i//n, ceil(314159266*i, n)
        u, v = x*x//s, ceil(y*y, s)
        lo, hi = s, s
        for k in range(8, 0, -1):
            den = 2*k*(2*k+1)*s
            lo, hi = s-ceil(v*hi, den), s-u*lo//den
            if k == 8:
                hi = s
            assert 0 <= lo <= hi <= s
        lo, hi = x*lo//s, min(s, ceil(y*hi, s))
        l, h = sine(i, n)
        assert lo*D <= s*l <= s*h <= hi*D, (i, lo, hi, l, h)
        if i >= n*81//1000:
            smallest = min(smallest, lo)
    assert smallest > s//4
    print("Sine table verified:", n//2+1, "entries, lower minimum from 0.081 =", smallest, flush=True)


# Independent proof of both inequalities. Use another grid, different
# branching, tighter R cap, no clipping of omega, and cross multiplication
# of unrounded products of 24-decimal sine bounds.
N = 21*10**6
assert N % 1000 == 0


@lru_cache(None)
def table(i):
    return sine(min(i, N-i), N)


def interval(lo, hi):
    assert 0 < lo <= hi < N
    l0, h0 = table(lo)
    l1, h1 = table(hi)
    return min(l0, l1), D if lo <= N//2 <= hi else max(h0, h1)


def dist2(l, h, z=0):
    return 0 if l <= z <= h else min((l-z)**2, (h-z)**2)


def verify(q):
    (ml, mh), (xl, xh), (hl, hh), (dl, dh), (el, eh) = q
    v = 2*(dist2(xl,xh)+dist2(dl,dh)+dist2(el,eh)) + 4*dist2(hl,hh)
    r4 = 4*(N**2//21-v) - 3*dist2(ml,mh,N//3)
    if r4 <= 0:
        return -1
    root = isqrt(7*dist2(ml,mh,N//7)+4*v)
    # Work with twice mu in grid units and only round the square root.
    twomu = min(2*N//7, 2*mh-root, ceil(r4, 2*ml+root))
    assert twomu > 0
    def core(l,h):
        return max(134*N//1000, l//4), min(533*N//1000, ceil(h,4))
    a = core(N+ml+4*(hl+dl), N+mh+4*(hh+dh))
    T = core(N+ml+4*(hl-dh), N+mh+4*(hh-dl))
    U = core(N+ml+4*(el-hh), N+mh+4*(eh-hl))
    b = core(N+ml-4*(hh+eh), N+mh-4*(hl+el))
    X = core(2*(N-mh)+4*xl, 2*(N-ml)+4*xh)
    Y = core(2*(N-mh)-4*xh, 2*(N-ml)-4*xl)
    if any(l > h for l, h in (a, T, U, b, X, Y)):
        return -1
    p = ceil(r4, 8*a[0])
    R = (a[0], min(a[1]+p, 534*N//1000))
    def pair(l,h):
        return max(414*N//1000, l), min(919*N//1000, h)
    au = pair((N+ml)//2+dl+el, ceil(N+mh,2)+dh+eh)
    tx = pair(T[0]+X[0], T[1]+X[1])
    if au[0] > au[1] or tx[0] > tx[1]:
        return -1
    sa0, sa = interval(*a)
    sb = interval(*b)[1]
    st = interval(*T)[1]
    su = interval(*U)[1]
    sx = interval(*X)[1]
    sau = interval(*au)[0]
    sr = interval(*R)[0]
    sm = interval(ml, mh)[1]
    co = table(N//2-max(abs(xl+2*hl), abs(xh+2*hh)))[0]

    def good(num, den):
        # C * r/(2a) < 2/9 and C * mu < 8a/9.
        assert den > 0
        return 9*num*r4 < 16*den*a[0]*N and 9*num*twomu < 16*den*a[0]

    # s=1 uses l=1-a-T, l'=1-b-U.
    ell1 = (max(81*N//1000,(N-mh)//2-2*hh), min(586*N//1000,ceil(N-ml,2)-2*hl))
    ell2 = (max(81*N//1000,(N-mh)//2+2*hl), min(586*N//1000,ceil(N-ml,2)+2*hh))
    if ell1[0] > ell1[1] or ell2[0] > ell2[1]:
        return -1
    for l, j, s0 in [(ell1,ell2,(N-a[1],N-a[0])), (X,Y,tx)]:
        sl = interval(*l)[0]
        sj = interval(*j)[0]
        if not good(sx*su*sm*D, sl*sj*sau*sr):
            return 0
        ssr = interval(s0[0]-p, s0[1])[0]
        num = sx*(D*(sa*sb*sl+su*st*sj) - co*sau*sl*sj)
        if num > 0 and not good(num, sa0*sl*sj*sau*ssr):
            return 0
    return 1


def independent_cover():
    full = lambda n: (-N*n//1000, N*n//1000)
    root = ((N*75//1000,N*595//1000),full(157),full(111),full(158),full(159))
    weights = (5,6,9,5,4)
    stack = [(root, 0)]
    depth = outside = passed = splits = 0
    while stack:
        q, k = stack.pop()
        depth = max(k, depth)
        t = verify(q)
        if t < 0:
            outside += 1
        elif t > 0:
            passed += 1
        else:
            splits += 1
            j = max(range(5), key=lambda i: (q[i][1]-q[i][0])*weights[i])
            lo, hi = q[j]
            m = (lo+hi)//2
            assert lo < m < hi
            for child in ((lo,m), (m,hi)):
                stack.append((q[:j]+(child,)+q[j+1:], k+1))
    assert passed+outside == splits+1
    print("Independent cover: outside",outside,"certified",passed,"splits",splits,"depth",depth,flush=True)


if __name__ == "__main__":
    if "--cover-only" not in sys.argv:
        go_table()
    if "--table-only" not in sys.argv:
        independent_cover()
