"""Independent batch35 references."""
from functools import lru_cache
import numpy as np,cmath,math

def debye(e_inf,e_s,omega,tau): return e_inf+(e_s-e_inf)/(1+1j*omega*tau)

def voronoi(width,height,seeds):
 y,x=np.indices((height,width))
 d=np.stack([(x-a)**2+(y-b)**2 for a,b in seeds]); return np.argmin(d,axis=0),np.min(d,axis=0)

def minbins(weights,capacity):
 # Recursively assign sorted items to multiset of residual capacities, symmetry quotient.
 w=tuple(sorted(weights,reverse=True))
 @lru_cache(None)
 def solve(i,res):
  if i==len(w):return len(res)
  x=w[i];ans=len(w)
  for j,y in enumerate(res):
   if y<x or (j and y==res[j-1]):continue
   q=list(res);q[j]-=x;ans=min(ans,solve(i+1,tuple(sorted(q,reverse=True))))
  return min(ans,solve(i+1,tuple(sorted(res+(capacity-x,),reverse=True))))
 return solve(0,())
def ptolemy(points):
 a,b,c,d=np.array(points)
 dist=lambda u,v:np.linalg.norm(u-v)
 return dist(a,c)*dist(b,d),dist(a,b)*dist(c,d)+dist(b,c)*dist(d,a)
