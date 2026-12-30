import sys,json,csv,collections
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()

def generate(n,seed,kind):
    def rand(k):
        nonlocal seed
        seed=(1664525*seed+1013904223)%2**32
        return (seed*k)//2**32
    def neighbors(u):
        i,j=divmod(u,n)
        return [n*r+c for r,c in ((i,j-1),(i,j+1),(i-1,j),(i+1,j)) if 0<=r<n and 0<=c<n]
    edges=[]
    visited={0}
    if kind=='dfs':
        stack=[0]
        while stack:
            u=stack[-1]; opts=[v for v in neighbors(u) if v not in visited]
            if opts:
                v=opts[rand(len(opts))]; visited.add(v);edges.append([u,v]);stack.append(v)
            else:
                stack.pop()
    elif kind=='prim':
        frontier=[[0,v] for v in neighbors(0)]
        while frontier:
            i=rand(len(frontier));u,v=frontier[i];frontier[i]=frontier[-1];frontier.pop()
            if v not in visited:
                visited.add(v);edges.append([u,v]);frontier.extend([v,w] for w in neighbors(v) if w not in visited)
    assert len(visited)==n*n
    return edges

def audit(n,edges):
    adj=[set() for _ in range(n*n)]
    assert len(edges)==n*n-1
    for u,v in edges:
        assert 0<=u<n*n and 0<=v<n*n and v not in adj[u] and u not in adj[v]
        assert abs(u//n-v//n)+abs(u%n-v%n)==1
        adj[u].add(v);adj[v].add(u)
    count=collections.Counter(map(len,adj));diam=0
    # Exhaustive all-source BFS, not double sweep.
    for start in range(n*n):
        d={start:0};q=collections.deque([start])
        while q:
            u=q.popleft()
            for v in adj[u]:
                if v not in d:d[v]=d[u]+1;q.append(v)
        assert len(d)==n*n
        diam=max(diam,max(d.values()))
    return dict(connected=n*n,dead=count[1],straight=count[2],branch3=count[3],branch4=count[4],diameter=diam),adj

def check(row):
    n,s,kind=row['n'],row['seed'],row['type'];e=generate(n,s,kind)
    assert row['edges']==e,(n,s,kind,'edge mismatch')
    stats,adj=audit(n,e)
    assert all(row['stats'][k]==x for k,x in stats.items()),(row,stats)
    path=row['stats']['path']
    assert len(path)==len(set(path))==stats['diameter']+1
    assert all(b in adj[a] for a,b in zip(path,path[1:]))
    return stats
if __name__=='__main__':
    raw=json.loads((p/'evidence/raw.json').read_text());assert len(raw)==48
    expected=[(n,s,t) for n in (8,12,16) for s in (1,7,11,31,101,419,1234,4294967295) for t in ('dfs','prim')]
    assert [(r['n'],r['seed'],r['type']) for r in raw]==expected
    results=[check(r) for r in raw]
    csvdata=list(csv.DictReader((p/'evidence/metrics.csv').open()))
    assert len(csvdata)==len(raw)
    for row,c,stats in zip(raw,csvdata,results):
        x=dict(size=row['n'],seed=row['seed'],type=row['type'],edges=len(row['edges']),connected=stats['connected'],dead=stats['dead'],degree2=stats['straight'],degree3=stats['branch3'],degree4=stats['branch4'],diameter=stats['diameter'])
        assert {k:str(v) for k,v in x.items()}==c
    extra=[(n,s,t) for n in (2,3,5,24) for s in (0,2,42,2**32-1) for t in ('dfs','prim')]
    actual=candidate(p,'const M=require("./core.js"); console.log(JSON.stringify('+json.dumps(extra)+'.map(([n,seed,type])=>{let edges=M.generate(n,seed,type);return {n,seed,type,edges,stats:M.stats(edges,n)}})))')
    for row in actual:check(row)
    summary={}
    for k in ('dead','diameter','branch3','branch4'):
        c=collections.Counter((a[k]>b[k])-(a[k]<b[k]) for a,b in zip(results[::2],results[1::2]))
        summary[k]=[c[1],c[0],c[-1]]
    print('PASS',sha(p),'48 archived and 32 extra exact edge lists, all-source graph distances degree counts and CSV, DFS >/=/<' , summary)
