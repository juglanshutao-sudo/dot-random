import numpy as np
from scipy.optimize import minimize
def perimeter(A,B,C,t):
 a,b,c=np.asarray(A),np.asarray(B),np.asarray(C)
 pts=[b+t[0]*(c-b),c+t[1]*(a-c),a+t[2]*(b-a)]
 return sum(np.linalg.norm(pts[i]-pts[(i+1)%3]) for i in range(3))
def orthic(A,B,C):
 a,b,c=np.asarray(A),np.asarray(B),np.asarray(C)
 q=[]
 for u,v,w in [(a,b,c),(b,c,a),(c,a,b)]:
  q.append(np.dot(u-v,w-v)/np.dot(w-v,w-v))
 return q
def check(A,B,C):
 ts=orthic(A,B,C); assert all(0<x<1 for x in ts)
 v=perimeter(A,B,C,ts)
 s=min([minimize(lambda t:perimeter(A,B,C,t),z,method='Powell',bounds=[(0,1)]*3,options={'xtol':1e-12,'ftol':1e-12,'maxiter':3000}) for z in ([.3,.5,.6],[.2,.3,.4],[.6,.4,.3])],key=lambda r:r.fun)
 assert s.success or abs(s.fun-v)<1e-8
 assert abs(s.fun-v)<1e-7,(s,v)
 return ts,v
