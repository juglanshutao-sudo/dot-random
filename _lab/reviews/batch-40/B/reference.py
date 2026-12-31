import numpy as np
from collections import Counter
from itertools import product
from fractions import Fraction

def rooms_ref(intervals):
    # Intervals half open. Process ends before starts at shared endpoint.
    events=sorted([(a,1) for a,b in intervals if a<b]+[(b,-1) for a,b in intervals if a<b])
    k=best=0
    for t,d in events:
        k+=d; best=max(best,k)
    return best

def poly_ref(a,b):
    c=Counter()
    for i,x in a:
        for j,y in b: c[i+j]+=x*y
    return [(i,c[i]) for i in sorted(c) if c[i]]

def dom_ref(adj):
    n=len(adj)
    neighborhood=[(1<<i)|sum(1<<j for j in neighbors) for i,neighbors in enumerate(adj)]
    cov=np.zeros(1<<n,dtype=np.int64)
    masks=np.arange(1<<n,dtype=np.int64)
    for i,ne in enumerate(neighborhood): cov|=np.where((masks>>i)&1,ne,0)
    valid=masks[cov==(1<<n)-1].tolist()
    best=min(int(k).bit_count() for k in valid)
    return best, [k for k in valid if int(k).bit_count()==best]

def thin_ref(image,kind):
    # Input binary 2D rectangular matrix; zero-padding supports edges consistently.
    a=np.array(image,bool); history=[]
    while True:
        before=a.copy()
        for phase in (0,1):
            p=np.pad(a,1); h,w=a.shape
            N=[p[0:h,1:w+1],p[0:h,2:w+2],p[1:h+1,2:w+2],p[2:h+2,2:w+2],p[2:h+2,1:w+1],p[2:h+2,0:w],p[1:h+1,0:w],p[0:h,0:w]]
            n,ne,e,se,s,sw,west,nw=N
            if kind=='zhang':
                ct=sum(v.astype(int) for v in N)
                trans=sum(((~N[i])&N[(i+1)%8]).astype(int) for i in range(8))
                t1,t2=(n&e&s,e&s&west)if phase==0 else(n&e&west,n&s&west)
                kill=a&(ct>=2)&(ct<=6)&(trans==1)&~t1&~t2
            else:
                C=(~n&(ne|e)).astype(int)+(~e&(se|s)).astype(int)+(~s&(sw|west)).astype(int)+(~west&(nw|n)).astype(int)
                N1=sum(v.astype(int)for v in (nw|n,ne|e,se|s,sw|west))
                N2=sum(v.astype(int)for v in (n|ne,e|se,s|sw,west|nw))
                m=((s|sw|~nw)&west) if phase==0 else ((n|ne|~se)&e)
                kill=a&(C==1)&(np.minimum(N1,N2)>=2)&(np.minimum(N1,N2)<=3)&~m
            a[kill]=False
        if np.array_equal(before,a):return a,history
        history.append(a.copy())
