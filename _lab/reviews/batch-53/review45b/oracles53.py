import math,cmath,itertools,functools,collections
def tir(n1,n2,theta,wavelength):
    s=math.sin(theta); c=math.cos(theta); q=math.sqrt((n1*s)**2-n2**2)
    # boundary impedances: tangential transverse wavevector q
    rs=(n1*c-1j*q)/(n1*c+1j*q)
    rp=(n2*n2*c-1j*n1*q)/(n2*n2*c+1j*n1*q)
    return rs,rp,cmath.phase(rs),cmath.phase(rp),cmath.phase(rp/rs),wavelength/(2*math.pi*q)
def maxinc(a):
    if not a:return 0
    best=[0]*len(a)
    for i,x in enumerate(a):best[i]=x+max([0]+[best[j] for j in range(i) if a[j]<x])
    return max(best)
def maxinc_brute(a):
    return max(sum(z) for n in range(1,len(a)+1) for z in itertools.combinations(a,n) if all(x<y for x,y in zip(z,z[1:]))) if a else 0
def cutcost(length,cuts):
    # enumerate all physically possible next cuts; independent tuple state with interval boundary lengths
    @functools.lru_cache(None)
    def step(done):
        if len(done)==len(cuts):return 0
        b=[0,*sorted(done),length]
        return min(next(r-l for l,r in zip(b,b[1:]) if l<c<r)+step(tuple(sorted((*done,c)))) for c in cuts if c not in done)
    return step(())
def matching(n,edges):
    # tree leaf-removal matching, optimal on forest (swap incident edge to leaf if needed)
    adj=[set() for _ in range(n)]
    for a,b in edges:adj[a].add(b);adj[b].add(a)
    q=collections.deque(i for i,x in enumerate(adj) if len(x)==1)
    got=0
    while q:
        a=q.popleft()
        if len(adj[a])!=1:continue
        b=next(iter(adj[a]));got+=1
        for x in list(adj[b]):
            adj[x].discard(b)
            if len(adj[x])==1:q.append(x)
        adj[b].clear()
    return got
def weighted_deg2(n,edges):
    # independent exhaustive subsets for <=18 edges
    best=0
    for bits in range(1<<len(edges)):
        deg=[0]*n;val=0
        for k,(a,b,w) in enumerate(edges):
            if bits>>k&1:
                deg[a]+=1;deg[b]+=1
                if deg[a]>2 or deg[b]>2:break
                val+=w
        else:best=max(best,val)
    return best
