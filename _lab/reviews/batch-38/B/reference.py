import math,itertools,numpy as np
from collections import deque
def catmull_rom(P,t,alpha):
 """Barry-Goldman repeated nonuniform linear interpolation, interval P1..P2."""
 P=np.array(P,float);knots=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**alpha)];a,b,c,d=knots;u=b+t*(c-b)
 def L(x,y,s,t):return ((t-u)*x+(u-s)*y)/(t-s)
 A=L(P[0],P[1],a,b);B=L(P[1],P[2],b,c);C=L(P[2],P[3],c,d)
 return L(L(A,B,a,c),L(B,C,b,d),b,c)
def min_coins(a,T):
 d=[None]*(T+1);d[0]=0;q=deque([0])
 while q:
  u=q.popleft()
  for c in a:
   v=u+c
   if v<=T and d[v] is None:d[v]=d[u]+1;q.append(v)
 return d
def tree_path(A,s,t):
 q=deque([s]);prev={s:None}
 while q:
  u=q.popleft()
  if u==t:break
  for v in A[u]:
   if v not in prev:prev[v]=u;q.append(v)
 path=[]
 while t is not None:path.append(t);t=prev[t]
 return path[::-1]
def tree_dist(A,s):
 d={s:0};q=deque([s])
 while q:
  u=q.popleft()
  for v in A[u]:
   if v not in d:d[v]=d[u]+1;q.append(v)
 return d
def bounded_coin(coins,stocks,T):
 best=None
 for counts in itertools.product(*(range(min(s,T//c)+1)for c,s in zip(coins,stocks))):
  if sum(c*k for c,k in zip(coins,counts))==T:
   cost=sum(counts)
   if best is None or cost<best:best=cost
 return best
