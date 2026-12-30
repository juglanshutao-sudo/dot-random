import math,itertools,numpy as np
from functools import lru_cache
def heat_step(u,r,theta):
 """Dirichlet zero interior, theta=1 BE, .5 CN."""
 n=len(u);L=np.diag([-2.]*n)+np.diag([1.]*(n-1),1)+np.diag([1.]*(n-1),-1)
 return np.linalg.solve(np.eye(n)-theta*r*L,(np.eye(n)+(1-theta)*r*L)@u)
def weighted_cover(n,sets,costs):
 masks=[sum(1<<j for j in s)for s in sets];N=1<<n;D=[float('inf')]*N;D[0]=0
 for m in range(N):
  for mask,c in zip(masks,costs):D[m|mask]=min(D[m|mask],D[m]+c)
 return D[-1]
def josephus(n,k,start=0):
 a=list(range(n));i=start;out=[]
 while a:i=(i+k-1)%len(a);out.append(a.pop(i))
 return out
def median(a,b):
 v=sorted(a+b);n=len(v)
 return (v[(n-1)//2]+v[n//2])/2
def floyd(A):
 d=np.array(A,dtype=float)
 for k in range(len(d)):d=np.minimum(d,d[:,k,None]+d[None,k,:])
 return d
def match(odds,d):
 @lru_cache(None)
 def go(q):
  if not q:return 0.
  a=q[0];return min(d[a,b]+go(q[1:i]+q[i+1:])for i,b in enumerate(q[1:],1))
 return go(tuple(odds))
