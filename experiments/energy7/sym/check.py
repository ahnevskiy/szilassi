"""Independent checks for branch 07.2. Run from the szilassi root.
Requires mpmath. Tests do not substitute for the argument in Note 45.
"""
import json
from pathlib import Path
from fractions import Fraction as F
import mpmath as m

m.mp.dps = 95
def bounds():
    # Exact rational bounds used in the proof.
    assert F(4,63)<(F(23,25)-F(2,3))**2
    assert F(4,63)<(F(8,5)-F(4,3))**2
    assert F(4,63)<(F(2,3)-F(1,14)-F(1,3))**2
    assert F(22,7)/14<F(9,40)
    assert F(22,7)**2/(4*21)<F(7,20)**2
    assert F(7,20)/(1-F(7,20)**2/2)<F(3,8)
    v=F(9,40)
    assert v<F(3,8) and v*(F(3,16)-v/4)<F(1,31)
    for w in [F(3,5),F(4)]: assert w/(4+w*w)>F(2,15)
    assert F(25,8)<F(333,106)  # 333/106 < pi
    print("Rational constants OK")

root=Path.cwd()
faces=json.loads((root / "experiments" / "surfaces" / "models" / "szilassi.json").read_text("utf8"))["faces"]
names=dict(zip("ABCDPQRSUTGEXY","124 145 235 256 012 045 023 056 034 016 135 246 136 346".split()))
labels=list(names.values())
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def cross(x,y):
    return m.matrix([x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]])
def unit(x):
    return x/m.norm(x)

def check(T,h):
    T,h=m.mpf(T),m.mpf(h)
    assert T>2*h>0
    cstar=m.tan(3*m.pi/7)
    u=h/T
    v=1-u
    l=h/(2*T*T)
    M=l+(1-2*u)/T
    gamma=T*T/h
    assert l/(l+M)<u and abs(gamma*l-m.mpf(".5"))<m.mpf("1e-80") and v<1-l/(l+M)
    p=1-2*u
    A=m.matrix([0,-1/(cstar*T),1])
    B=m.matrix([0,1/(cstar*T),1])
    C=m.matrix([-1/(p*T),1/(p*cstar),0])
    D=-C
    planes=m.matrix([[1,1,-gamma,-gamma],[0,0,-u,1-u],[0,1,0,0],
                     [-l,-M,0,1],[0,0,v,v-1],[1,0,0,0],[-M,-l,1,0]])
    verts={}
    signs={}
    for s in labels:
        bary=m.lu_solve(m.matrix([[planes[int(k),j] for j in range(4)] for k in s]+[[1]*4]),[0,0,0,1])
        verts[s]=sum((bary[i]*V for i,V in enumerate([A,B,C,D])),m.matrix(3,1))
        for f,d in enumerate(planes*bary):
            if str(f) in s:assert abs(d)<m.mpf('1e-70')
            else:
                assert abs(d)>m.mpf('1e-55')
                signs[s,f]=int(m.sign(d))
    # Direct oriented boundary angles, with reflex corners.
    defect={s:2*m.pi for s in labels}
    normals=[]
    for cycle in faces.values():
        edges=[verts[b]-verts[a] for a,b in zip(cycle,cycle[1:]+cycle[:1])]
        n=unit(sum((cross(verts[a],e) for a,e in zip(cycle,edges)),m.matrix(3,1)))
        normals.append(n)
        total=0
        for i,s in enumerate(cycle):
            u1,u2=edges[i-1],edges[i]
            turn=m.atan2(dot(n,cross(u1,u2)),dot(u1,u2))
            total+=turn
            defect[s]-=m.pi-turn
        assert abs(total-2*m.pi)<m.mpf('1e-60')
    def omega(s):
        a,b,c=[normals[int(i)] for i in s]
        return 2*m.atan2(abs(dot(a,cross(b,c))),1+dot(a,b)+dot(b,c)+dot(c,a))/m.pi
    def close(x,y):
        assert abs(x-y)<m.mpf("1e-55"),(x,y)
    for q,s in enumerate(labels):
        assert (defect[s]>0)==(q<6)
        close(abs(defect[s])/m.pi,omega(s))
    a,c,p,r,t,g,x=[omega(names[k]) for k in "ACPRTGX"]
    j,b,L,H=[omega(s) for s in ["024","035","013","123"]]
    close(a,2-p-j)
    close(c,r+b)
    close(x,2-L-t)
    close(a+c,2+g+H)
    close(r,L+p+H)
    close(r+t+x,2+p+H)
    def f(U,V):
        return m.atan2(2,m.cot(m.pi*U/2)-m.cot(m.pi*V/2))
    close(f(p,j),f(r,b)-f(L,t))
    E=sum(d**2 for d in defect.values())/m.pi**2
    assert E>m.mpf(48)/7
    eps=max(abs(d-m.mpf(k)/7) for d,k in zip([a,c,p,r,t,g,x],[6,8,0,4,4,0,6]))
    close(verts[names["G"]][2],h/T/(h/T+M))
    assert abs(verts[names["G"]][2]-h/(1+h))<10*h/T
    return E,eps,signs

if __name__=="__main__":
    bounds()
    ref=None
    for h in ["0.125","1","8"]:
        for n in [2,4,8,12]:
            E,e,signs=check(10**n,h)
            if ref is None:ref=signs
            assert signs==ref
            print("h",h,"T=10^"+str(n),"E/pi^2",m.nstr(E,15),"max defect error / pi",m.nstr(e,5))
        assert e<m.mpf("1.e-9")
    print("12 high precision direct reconstructions OK")
