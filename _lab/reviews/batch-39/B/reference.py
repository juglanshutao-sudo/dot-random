import math,itertools,numpy as np
from scipy.integrate import quad
from collections import deque,Counter
def biot_ring(rho,z,R=1):
 """Dimensionless circular loop Biot-Savart cylindrical components, mu0 I/4pi factored out."""
 def f(t,i):
  d=(R*R+rho*rho+z*z-2*R*rho*np.cos(t))**1.5
  return (R*z*np.cos(t) if i==0 else R*(R-rho*np.cos(t)))/d
 return [quad(lambda t:f(t,i),0,2*np.pi,epsabs=1e-12,epsrel=1e-12,limit=200)[0]for i in [0,1]]
def point_seg(P,A,B):
 P,A,B=map(np.asarray,(P,A,B));v=B-A;t=np.clip(np.dot(P-A,v)/np.dot(v,v),0,1)if np.dot(v,v)>0 else 0
 return np.linalg.norm(P-(A+t*v))
def weighted_tree_independent(w,edges):
 n=len(w)
 return max(sum(w[i]for i in range(n)if m>>i&1) for m in range(1<<n)if not any((m>>u&1)and(m>>v&1)for u,v in edges))
def spanning(n,edges):
 for q in itertools.combinations(range(len(edges)),n-1):
  group=[{i}for i in range(n)];ok=True
  for i in q:
   u,v,_=edges[i];a=next(x for x in group if u in x);b=next(x for x in group if v in x)
   if a is b:ok=False;break
   a.update(b);group.remove(b)
  if ok and len(group)==1:yield sum(edges[i][2]for i in q),q
