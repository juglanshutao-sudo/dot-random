import numpy as np
from itertools import combinations
from collections import Counter
from fractions import Fraction as F

def oscillator_reference(x,v,omega,dt,steps,method):
    # state vector [position, velocity]. Matrix multiplication independent.
    k=omega**2;h=dt
    if method=='explicit':M=np.array([[1,h],[-k*h,1]])
    elif method=='symplectic':M=np.array([[1-k*h*h,h],[-k*h,1]])
    elif method=='verlet':M=np.array([[1-k*h*h/2,h],[-k*h*(1-k*h*h/4),1-k*h*h/2]])
    else:raise ValueError(method)
    y=np.array([x,v]);a=np.array([np.linalg.matrix_power(M,i)@y for i in range(steps+1)])
    return a

def cut_ref(n,edges):
    # representative partitions with vertex 0 in left. Evaluate weighted crossing.
    M=np.arange(1,1<<(n-1),dtype=np.int64)<<1
    # M is right and excludes vertex 0
    C=np.zeros(len(M),dtype=np.int64)
    for u,v,w in edges:
        C+=w*(((M>>u)^(M>>v))&1)
    return int(C.min()),M[C==C.min()].tolist()

def lps_ref(s):
    n=len(s);best=0
    for m in range(1<<n):
        c=m.bit_count()
        if c<=best:continue
        a=''.join(s[i]for i in range(n)if(m>>i)&1)
        if a==a[::-1]:best=c
    return best

def edge_match_ref(p,w):
    n=len(p);M=np.arange(1<<(n-1),dtype=np.int64);taken=np.zeros(len(M),dtype=np.int64);valid=np.ones(len(M),bool);scores=np.zeros(len(M),dtype=np.int64)
    for i in range(1,n):
        elig=((M>>(i-1))&1).astype(bool);mask=(1<<i)|(1<<p[i]);valid&=~(elig&((taken&mask)!=0));taken|=np.where(elig,mask,0);scores+=np.where(elig,w[i],0)
    return int(scores[valid].max()),int(valid.sum())
