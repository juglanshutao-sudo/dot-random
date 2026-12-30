import json,itertools,subprocess,random,heapq,collections
rng=random.Random(99)
cases=[]
for n in range(2,6):
    cases.extend([n,list(s)] for s in itertools.product(range(n),repeat=n-2))
for _ in range(100):
    n=rng.randrange(2,33)
    cases.append([n,[rng.randrange(n) for _ in range(n-2)]])
js="""const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([n,s])=>{let d=M.decode(n,s);return [d,M.encode(n,d.edges)]})))"""
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
key=lambda es:sorted(tuple(sorted(e)) for e in es)
for (n,s),(d,e) in zip(cases,out):
    degree=[1+s.count(i) for i in range(n)];h=[i for i,v in enumerate(degree) if v==1];heapq.heapify(h)
    edges=[]
    for t,x in enumerate(s):
        leaf=heapq.heappop(h);edges.append([leaf,x]);degree[leaf]-=1;degree[x]-=1
        if degree[x]==1:heapq.heappush(h,x)
        assert d['trace'][t]==dict(leaf=leaf,neighbor=x,edges=edges,degree=degree)
    edges.append(sorted(h));assert key(d['edges'])==key(edges)
    assert e['seq']==s
    rem=list(edges)
    for t,x in enumerate(s):
        deg=collections.Counter(v for a in rem for v in a)
        leaf=min(v for v,k in deg.items() if k==1)
        edge=next(a for a in rem if leaf in a);assert x in edge;rem.remove(edge)
        z=e['trace'][t]
        assert z['leaf']==leaf and z['neighbor']==x and z['seq']==s[:t+1] and key(z['remaining'])==key(rem)
print('PASS',len(cases),'independent min-heap Prüfer decode + graph-degree removal encode and exact trace')
