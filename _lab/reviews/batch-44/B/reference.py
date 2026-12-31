import numpy as np, math
from scipy.special import j0,j1
from scipy.integrate import quad
from itertools import combinations
from collections import deque,Counter
def airy(x):
    return 1.0 if x==0 else 2*j1(x)/x
def weighted_cover(L,R,edges):
    n=len(L)+len(R);M=np.arange(1<<n,dtype=np.int64)
    ok=np.ones(len(M),bool);W=np.zeros(len(M),dtype=np.int64)
    for u,v in edges:ok&=(((M>>u)&1)|((M>>(len(L)+v))&1)).astype(bool)
    for i,w in enumerate(L+R):W+=((M>>i)&1)*w
    best=int(W[ok].min());return best,M[ok&(W==best)]
def lcis(A,B):
    # Enumerate A subsequences, greedily locate in B; strictly increasing.
    best=[]
    for m in range(1<<len(A)):
        if m.bit_count()<=len(best):continue
        v=[A[i]for i in range(len(A))if(m>>i)&1]
        if any(x>=y for x,y in zip(v,v[1:])):continue
        j=iter(B)
        if all(any(x==y for y in j)for x in v):best=v
    return best
