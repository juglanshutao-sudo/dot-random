import math, numpy as np
from itertools import product
from collections import deque,Counter

def wave(k,h,g):
    omega=math.sqrt(g*k*math.tanh(k*h))
    z=complex(k,1e-22);d=np.sqrt(g*z*np.tanh(z*h)).imag/1e-22
    return omega,omega/k,d

def dct_matrix(n):
    k=np.arange(n)[:,None];i=np.arange(n)[None,:]
    M=np.sqrt(2/n)*np.cos(np.pi*k*(i+.5)/n);M[0,:]=1/math.sqrt(n)
    return M

def haar_matrix(n):
    rows=[np.ones(n)/math.sqrt(n)]
    for L in [n>>i for i in range(int(math.log2(n)))]:
        for a in range(0,n,L):
            v=np.zeros(n);v[a:a+L//2]=1/math.sqrt(L);v[a+L//2:a+L]=-1/math.sqrt(L);rows.append(v)
    return np.array(rows)

def arborescence(n,root,edges):
    candidates=[[i for i,(a,b,w)in enumerate(edges)if b==v and a!=v]for v in range(n)if v!=root]
    best=None;witness=None
    for ix in product(*candidates):
        par={edges[i][1]:edges[i][0]for i in ix};ok=True
        for v in range(n):
            seen=set()
            while v!=root:
                if v in seen or v not in par:ok=False;break
                seen.add(v);v=par[v]
            if not ok:break
        if ok:
            w=sum(edges[i][2]for i in ix)
            if best is None or w<best:best=w;witness=ix
    return best,witness

def distinct_nonempty(s):
    a={''}
    for c in s:a|={x+c for x in a}
    return len(a)-1

def distinct_count(s):
    # independent partition by final character, updating only that class.
    end={};total=1;prefix=[total]
    for c in s:
        old=end.get(c,0);end[c]=total;total=2*total-old;prefix.append(total)
    return total,prefix

def distance_pairs(n,edges,K):
    a=[[]for _ in range(n)]
    for e in edges:
        i,j=e[:2];w=e[2]if len(e)==3 else 1;a[i].append((j,w));a[j].append((i,w))
    count=0;raw=[]
    for i in range(n):
        q=[(i,-1,0)]
        d={}
        for u,p,x in q:
            d[u]=x
            for v,w in a[u]:
                if v!=p:q.append((v,u,x+w))
        for j in range(i+1,n):
            if d[j]<=K:count+=1
        raw.append([d[j]for j in range(n)])
    return count,raw
