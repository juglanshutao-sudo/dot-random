"""Independent reference routines for batch 35."""
import numpy as np,math,itertools
from collections import deque
from functools import lru_cache
def debye_frequency(eInf,eS,tau,omega):
 return eInf+(eS-eInf)/(1+1j*omega*tau)
def debye_step(eInf,eS,tau,t):
 return eInf+(eS-eInf)*(-math.expm1(-t/tau))
def nearest_grid(W,H,seeds):
 xy=np.mgrid[:H,:W];d=np.stack([(xy[1]-x)**2+(xy[0]-y)**2 for x,y in seeds])
 return d.min(axis=0),d.argmin(axis=0)
def optimum_bins(a,C):
 a=tuple(sorted(a,reverse=True))
 @lru_cache(None)
 def rec(i,left):
  if i==len(a):return len(left)
  v=a[i];opts=[]
  for k,r in enumerate(left):
   if k and r==left[k-1]:continue
   if r>=v:opts.append(rec(i+1,tuple(sorted(left[:k]+(r-v,)+left[k+1:]))))
  opts.append(rec(i+1,tuple(sorted(left+(C-v,)))))
  return min(opts)
 return rec(0,())
def coin_difference(a):
 @lru_cache(None)
 def V(i,j):
  if i>j:return 0
  return max(a[i]-V(i+1,j),a[j]-V(i,j-1))
 return V(0,len(a)-1)
def distances(A,src):
 d=[None]*len(A);d[src]=0;q=deque([src])
 while q:
  i=q.popleft()
  for j in A[i]:
   if d[j] is None:d[j]=d[i]+1;q.append(j)
 return d
def min_jumps(a):
 n=len(a);d=[None]*n
 if not n:return d
 d[0]=0;q=deque([0])
 while q:
  i=q.popleft()
  for j in range(i+1,min(n,i+a[i]+1)):
   if d[j] is None:d[j]=d[i]+1;q.append(j)
 return d
