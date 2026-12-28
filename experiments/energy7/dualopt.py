from dual import *
from scipy.special import expit
from scipy.optimize import minimize
I,J,K = tri.T
sign=np.array([1]*6+[-1]*8)
def cross(u,v):
 a,b,c=u.T;x,y,z=v.T
 return np.array([b*z-c*y,c*x-a*z,a*y-b*x]).T
def make(x):
 # x[0:2] = log u/(v-u), log (1-v)/(v-u); x[2:4] normalized r,s; x[4:6] outer ratios.
 h,k=np.exp(x[:2]); a,b,c,d=expit(x[2:6]); t=1/(1+h+k)
 u=h*t; w=k*t; v=1-w; r=u+t*a; s=u+t*b
 A=1-s; B=1-r
 f=u*c; g=w*d
 F=np.array([[1.,1,-1,-1],[0.,0,-u,1-u],[0.,1,0,0],[-r*g,-A*(1-g),0,g],[0.,0,v,-w],[1.,0,0,0],[-r*(1-f),-A*f,f,0]])
 H=np.exp(np.r_[x[6:9],0.])
 L=np.array([[np.exp(x[9]),0,0],[x[10],np.exp(x[11]),0],[x[12],x[13],1.]])
 W=np.vstack((L,-L.sum(0)))*H[:,None]
 N=F@W; length=np.linalg.norm(N,axis=1)
 n=N/length[:,None]
 def back(G):
  gN=(G-n*np.sum(G*n,1)[:,None])/length[:,None]
  dF=gN@W.T;dW=F.T@gN
  du=-dF[1,2]-dF[1,3]
  dw=-dF[4,2]-dF[4,3]
  dr=-g*dF[3,0]-(1-f)*dF[6,0]
  ds=(1-g)*dF[3,1]+f*dF[6,1]
  df=r*dF[6,0]-A*dF[6,1]+dF[6,2]
  dg=-r*dF[3,0]+A*dF[3,1]+dF[3,3]
  du+=dr+ds+c*df;dw+=d*dg
  dt=dr*a+ds*b
  total=u*du+w*dw+t*dt
  dH=np.sum(dW[:3]*W[:3],1)
  dL=dW[:3]*H[:3,None]-dW[3]
  return np.array([u*(du-total),w*(dw-total),t*a*(1-a)*dr,t*b*(1-b)*ds,u*c*(1-c)*df,w*d*(1-d)*dg,*dH,dL[0,0]*L[0,0],dL[1,0],dL[1,1]*L[1,1],dL[2,0],dL[2,1]])
 return n,back,[u,v,r,s,f,1-g],1/H,np.linalg.inv(L).T
def score(x,detail=False):
 n,back,vals,weights,aff=make(x)
 a,b,c=n[I],n[J],n[K]
 bc=cross(b,c);ca=cross(c,a);ab=cross(a,b)
 det=np.sum(a*bc,1);p=1+np.sum(a*b+b*c+c*a,1)
 area=2*np.arctan2(det,p)
 E=area@area
 if detail:return E,abs(area)*sign/pi,vals,weights,aff,n
 factor=(4*area/(det*det+p*p))[:,None]
 GU=factor*p[:,None];GV=-factor*det[:,None]
 out=np.zeros_like(n)
 np.add.at(out,I,GU*bc+GV*(b+c))
 np.add.at(out,J,GU*ca+GV*(c+a))
 np.add.at(out,K,GU*ab+GV*(a+b))
 return E,back(out)
def trials(label='main',starts=20,bounds=4,base=0):
 from time import perf_counter
 t=perf_counter();data=[];emin=1e10
 for i in range(base,base+starts):
  x=np.random.default_rng([2026122807,i]).normal(size=14)
  result=minimize(score,x,method='L-BFGS-B',jac=True,bounds=[(-bounds,bounds)]*14,options={'ftol':1.e-14,'gtol':1.e-9,'maxiter':1600,'maxcor':25})
  x=result.x; ev,k,q,w,aff,n=score(x,True)
  data.append(dict(index=i,x=x.tolist(),E=ev,k=k.tolist(),values=q,weights=w.tolist(),aff=aff.tolist(),normals=n.tolist(),iter=result.nit,converged=bool(result.success)))
  if ev<emin:
   print(i,round(ev,9),round(ev/pi**2,10),np.round(k,5),np.round(x,4),round(perf_counter()-t,2),flush=True);emin=ev
  (home/('explore-'+label+'.json')).write_text(json.dumps(data),encoding='utf8')
if __name__=='__main__':
 import sys
 from scipy.optimize import check_grad
 a=np.random.default_rng(2026122807).normal(size=14)*.45
 print('check',check_grad(lambda x:score(x)[0],lambda x:score(x)[1],a,epsilon=1e-7))
 E,k,q,w,aff,n=score(a,True)
 real,n1=direct(position(q,w,aff))
 print(np.max(abs(n-n1)),np.max(abs(k*pi-real)))
 trials(sys.argv[1],int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]) if len(sys.argv)>4 else 0)
