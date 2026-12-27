"""Second check for C:15634. Fix k3,k4,k5 and maximize A."""
import json
from pathlib import Path


def maximum(n):
    best=None
    arg=None
    count=0
    # A and B may vanish in this relaxation. C,D are signs of nonzero D(v).
    for z in range(-n,n+1):
        for v in range(-n,n+1):
            y=min(n,(28*z-9*v-1)//22)
            if y < -n: continue
            for u in range(-n,n+1):
                x=max(-n,1+(-3*u-2*v)//5)
                if x>n:continue
                t=min(n,(156*z-2496*u+2664*v)//259)
                if t < -n:continue
                count+=1
                val=58448*y-23040*x-75308*z+1407*t
                if best is None or val>best:
                    best=val
                    arg=[x,y,z,u,v,t]
    return dict(bound=n,maxA=best,argmax=arg,eligibleTriples=count,allTriples=(2*n+1)**3)


if __name__ == "__main__":
    report = json.loads(Path(__file__).with_name("reverse.json").read_bytes())
    bounds = [maximum(n) for n in (60, 82, 83)]
    if bounds != report["maxima"] or bounds[1]["maxA"] != -230 or bounds[2]["maxA"] < 1:
        raise ValueError("reverse bound differs from the original scan")
    print("C:15634, independent maximum of A:", [r["maxA"] for r in bounds])
