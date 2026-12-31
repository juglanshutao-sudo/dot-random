import math,numpy as np
from scipy.special import fresnel
def intensity(v):
 s,c=fresnel(v);return 0.5*((.5+c)**2+(.5+s)**2)
def steiner(P):
 V=np.asarray(P,dtype=float);c=V.mean(axis=0);D=V-c
 Q=D.T@D/6
 val,vec=np.linalg.eigh(Q);order=np.argsort(val)[::-1]
 return c,Q,np.sqrt(val[order]),vec[:,order],math.pi*math.sqrt(np.linalg.det(Q))
def hysteresis(mag,lo,hi):
 m=np.asarray(mag);R,C=m.shape
 weak={tuple(v) for v in np.argwhere((m>=lo)&(m>0))}
 strong={tuple(v) for v in np.argwhere((m>=hi)&(m>0))}
 seen=strong.copy();todo=list(seen)
 while todo:
  y,x=todo.pop()
  for dy,dx in ((-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)):
   p=(y+dy,x+dx)
   if p in weak and p not in seen:seen.add(p);todo.append(p)
 out=np.zeros_like(m,dtype=bool)
 for y,x in seen:out[y,x]=True
 return out
