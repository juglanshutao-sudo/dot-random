"""Independent reference routines, frozen project schema adapters in Pxxx-oracle.py."""
import math,itertools
from functools import lru_cache
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline,PchipInterpolator
import numpy as np
def vdp(mu,x0,v0,times):
 return solve_ivp(lambda t,u:(u[1],mu*(1-u[0]*u[0])*u[1]-u[0]), (0,float(times[-1])),(x0,v0), t_eval=times,method='DOP853',rtol=2e-13,atol=2e-14).y.T
def interpolate(x,y,xx):
 return CubicSpline(x,y,bc_type='natural')(xx),PchipInterpolator(x,y)(xx)
def clique(n,edges):
 E={frozenset(e) for e in edges}
 for size in range(n,-1,-1):
  matches=[a for a in itertools.combinations(range(n),size) if all(frozenset(e) in E for e in itertools.combinations(a,2))]
  if matches:return size,matches
def medians(seq):
 import statistics
 return [statistics.median(seq[:i]) for i in range(1,len(seq)+1)]
def partitions(s):
 if not s:return [()]
 out=[]
 for end in range(1,len(s)+1):
  q=s[:end]
  if q==q[::-1]:out.extend((q,)+tail for tail in partitions(s[end:]))
 return out
@lru_cache(None)
def triangulations(lo,hi):
 if hi-lo<2:return ((),)
 return tuple(((lo,k,hi),)+a+b for k in range(lo+1,hi) for a in triangulations(lo,k) for b in triangulations(k,hi))
def triangle_perimeter(pts,tri):
 return sum(math.dist(pts[i],pts[j])for i,j in zip(tri,tri[1:]+tri[:1]))
