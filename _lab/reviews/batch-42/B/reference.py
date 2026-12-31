import numpy as np
from collections import deque
from itertools import product
from scipy.integrate import quad
import math

def pendulum_period(g,L,theta):
    # finite amplitude via elliptic integral transformed to regular integrand.
    k=math.sin(theta/2)
    K=quad(lambda u:1/math.sqrt(1-k*k*math.sin(u)**2),0,math.pi/2,epsabs=1e-13,epsrel=1e-13)[0]
    return 4*math.sqrt(L/g)*K

def closure(n,edges,reflexive=False):
    a=np.zeros((n,n),bool)
    for u,v in edges:a[u,v]=True
    if reflexive:np.fill_diagonal(a,True)
    for k in range(n):a|=np.outer(a[:,k],a[k,:])
    return a.astype(int).tolist()

def osa(a,b):
    # shortest path DAG on (consumed prefix lengths), forward transitions including adjacent disjoint swap.
    n,m=len(a),len(b);d=np.full((n+1,m+1),n+m+1,dtype=int);d[0,0]=0
    for i in range(n+1):
     for j in range(m+1):
      c=d[i,j]
      if i<n:d[i+1,j]=min(d[i+1,j],c+1)
      if j<m:d[i,j+1]=min(d[i,j+1],c+1)
      if i<n and j<m:d[i+1,j+1]=min(d[i+1,j+1],c+(a[i]!=b[j]))
      if i+1<n and j+1<m and a[i]==b[j+1] and a[i+1]==b[j]:d[i+2,j+2]=min(d[i+2,j+2],c+1)
    return int(d[n,m]),d.tolist()
def true_dl(a,b):
    # Uniform cost edit graph for small alphabet strings; distance ≤ max length,
    # restrict generated length to max(lengths) by edit script monotonic bound.
    if a==b:return 0
    alpha=set(a+b);limit=max(len(a),len(b));q=deque([(a,0)]);seen={a}
    while q:
     s,k=q.popleft()
     c=[]
     for i in range(len(s)):
      c.append(s[:i]+s[i+1:])
      c.extend(s[:i]+x+s[i+1:]for x in alpha if x!=s[i])
      if i+1<len(s):c.append(s[:i]+s[i+1]+s[i]+s[i+2:])
     if len(s)<limit:
      for i in range(len(s)+1):c.extend(s[:i]+x+s[i:]for x in alpha)
     for t in c:
      if t==b:return k+1
      if t not in seen:seen.add(t);q.append((t,k+1))
    raise RuntimeError()

def tree_iso(n,A,B):
    aa=[set()for _ in range(n)];bb=[set()for _ in range(n)]
    for u,v in A:aa[u].add(v);aa[v].add(u)
    for u,v in B:bb[u].add(v);bb[v].add(u)
    order=sorted(range(n),key=lambda u:(-len(aa[u]),u))
    candidates=[[v for v in range(n)if len(bb[v])==len(aa[u])]for u in range(n)]
    def dfs(k,assign,used):
        if k==n:return dict(assign)
        u=order[k]
        for v in candidates[u]:
            if v in used:continue
            if all((x in aa[u])==(y in bb[v])for x,y in assign.items()):
                assign[u]=v;used.add(v);r=dfs(k+1,assign,used)
                if r is not None:return r
                del assign[u];used.remove(v)
        return None
    return dfs(0,{},set())
