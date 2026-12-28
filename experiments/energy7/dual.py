from pathlib import Path
import numpy as np
from math import pi
import json,os
root=Path(os.environ.get('SOURCE', Path(__file__).resolve().parents[2]))
home=Path(__file__).parent
face=json.loads((root/'experiments'/'surfaces'/'models'/'szilassi.json').read_text('utf8'))['faces']
labels='124 145 235 256 012 045 023 056 034 016 135 246 136 346'.split()
tri=np.array([[int(k) for k in s] for s in labels])
def forms(vals):
 u,v,r,s,t,h=vals
 I=r*(1-t)/t
 M=(1-s)*h/(1-h)
 return np.array([[1.,1,-1,-1],[0.,0,-u,1-u],[0.,1,0,0],[-r,-M,0,1],[0.,0,-v,1-v],[1.,0,0,0],[-I,-(1-s),1,0]])
def position(vals,w,aff):
 q=forms(vals)
 verts={}
 for m,s in zip(tri,labels):
  p=np.linalg.solve(np.vstack((q[m],w)),[0.,0,0,1])
  verts[s]=((w*p)[:3]@aff)
 return verts
def direct(verts):
 k={s:2*pi for s in labels};ns=[]
 for f in face.values():
  x=np.array([verts[s] for s in f])
  e=np.roll(x,-1,0)-x
  n=np.cross(x,e).sum(0);n/=np.linalg.norm(n);ns.append(n)
  u=np.roll(e,1,0)
  turns=np.arctan2(np.cross(u,e)@n,np.sum(u*e,1))
  assert abs(sum(turns)-2*pi)<1e-5
  for s,a in zip(f,turns):k[s]-=pi-a
 return np.array(list(k.values())),np.array(ns)
def gauss(n):
 a,b,c=n[tri].transpose((1,0,2))
 d=(np.cross(a,b)*c).sum(1)
 g=1+(a*b+b*c+c*a).sum(1)
 return 2*np.arctan2(d,g)
if __name__=='__main__':
 vals=[.2,.7,.5,.5,.05,.95]
 w=np.array([.6,.7,1.,1.4])
 aff=np.eye(3)
 v=position(vals,w,aff)
 K,n=direct(v)
 W=np.vstack((np.linalg.inv(aff).T,-np.linalg.inv(aff).T.sum(0)))/w[:,None]
 ori=np.sum(forms(vals)@W*n,1)
 print('oriented',np.sign(ori))
 print('direct',K/pi)
 print('g',gauss(n)/pi)
 print('signs',np.sign(gauss(n)/K))
 print('n',n)
 print('K²',K@K)
