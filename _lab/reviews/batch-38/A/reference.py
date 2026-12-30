import numpy as np,math,itertools,heapq
from scipy.special import comb
from scipy.integrate import quad

def bezier(pts,t):
 p=np.asarray(pts,float);n=len(p)-1;i=np.arange(n+1)
 b=comb(n,i)*np.asarray(t)[...,None]**i*(1-np.asarray(t)[...,None])**(n-i);return b@p

def elevate(p):
 p=np.array(p,float);n=len(p)-1;q=[p[0]]
 for i in range(1,n+1):q.append(i/(n+1)*p[i-1]+(1-i/(n+1))*p[i])
 q.append(p[-1]);return np.array(q)

def coin_ref(coins,total):
 # exact unweighted BFS on reachable sums.
 d={0:0};q=[0]
 for v in q:
  for c in coins:
   u=v+c
   if u<=total and u not in d:d[u]=d[v]+1;q.append(u)
 return d.get(total)

def catmullrom(points,t,alpha):
 p=np.asarray(points,float);k=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1)**alpha)]
 u=k[1]+t*(k[2]-k[1]);interp=lambda a,b,x,y:(y-u)/(y-x)*a+(u-x)/(y-x)*b
 A=[interp(p[i],p[i+1],k[i],k[i+1]) for i in range(3)]
 B=[interp(A[i],A[i+1],k[i],k[i+2]) for i in range(2)]
 return interp(B[0],B[1],k[1],k[2])
def bounded_coin(coins,stock,total):
 best=math.inf;solutions=[]
 for u in itertools.product(*(range(q+1) for q in stock)):
  if sum(a*b for a,b in zip(coins,u))==total:
   s=sum(u)
   if s<best:best=s;solutions=[u]
   elif s==best:solutions.append(u)
 return (None if best==math.inf else best),solutions
