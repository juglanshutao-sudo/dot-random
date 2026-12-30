import math,itertools,numpy as np
from functools import lru_cache
def newton_radius(R,t):return math.sqrt(t*(2*R-t))
def min_circle(P):
 P=np.asarray(P,dtype=float);candidates=[(p,0.)for p in P]
 for a,b in itertools.combinations(P,2):
  c=(a+b)/2;candidates.append((c,float(np.linalg.norm(a-c))))
 for a,b,c in itertools.combinations(P,3):
  M=2*np.stack([b-a,c-a]);v=np.array([np.dot(b,b)-np.dot(a,a),np.dot(c,c)-np.dot(a,a)])
  if abs(np.linalg.det(M))<1e-10:continue
  center=np.linalg.solve(M,v);candidates.append((center,float(np.linalg.norm(a-center))))
 fits=[(r,c)for c,r in candidates if np.max(np.linalg.norm(P-c,axis=1))<=r+1e-7]
 return min(fits,key=lambda x:x[0])
def route_cost(P,p):return sum(math.dist(P[i],P[j])for i,j in zip(p,p[1:]))
def tsp_permutation(P):
 n=len(P);return min((route_cost(P,(0,)+p+(0,)),(0,)+p+(0,))for p in itertools.permutations(range(1,n)))
def rgs(n,prefix=()):
 if len(prefix)==n:yield prefix;return
 for x in range(max(prefix,default=-1)+2):yield from rgs(n,prefix+(x,))
def hist(a):
 best=0
 for i in range(len(a)):
  height=float('inf')
  for j in range(i,len(a)):
   height=min(height,a[j]);best=max(best,height*(j-i+1))
 return best
