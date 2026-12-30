import sys,json,itertools,functools,random,collections
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def gen(n,density,seed):
    e=[]
    for a,b in itertools.combinations(range(1,n+1),2):
        seed=(1664525*seed+1013904223)%2**32
        if 100*seed<density*2**32:e.append([a,b])
    return e
def oracle(n,e):
    e=sorted({tuple(sorted(x)) for x in e});adj={i:{b if a==i else a for a,b in e if a==i or b==i} for i in range(1,n+1)}
    def heur(mode):
        c={};steps=[]
        for k in range(n):
            available=[i for i in adj if i not in c];used={i:{c[j] for j in adj[i] if j in c} for i in available}
            f=lambda i:(len(adj[i]),-i) if mode=='greedy' else (len(used[i]),len(adj[i]-set(c)),-i)
            i=max(available,key=f);color=next(x for x in range(1,n+1) if x not in used[i])
            steps.append(dict(vertex=i,color=color,saturation=len(used[i]),degree=len(adj[i]),uncolored=len(adj[i]-set(c)),used=sorted(used[i])))
            c[i]=color
        return dict(colors=[c[i] for i in adj],count=max(c.values()),steps=steps)
    masks=[sum(1<<(j-1) for j in adj[i]) for i in adj]
    independent=[all(not (masks[i]&x) for i in range(n) if x&(1<<i)) for x in range(1<<n)]
    @functools.lru_cache(None)
    def dp(x):
        if not x:return 0
        z=x;lowest=x&-x;ans=n
        while z:
            if z&lowest and independent[z]:ans=min(ans,1+dp(x^z))
            z=(z-1)&x
        return ans
    return dict(edges=[list(x) for x in e],greedy=heur('greedy'),dsatur=heur('dsatur'),opt=dp((1<<n)-1))
def audit(r):
    n,e=r['n'],r['edges'];o=oracle(n,e)
    assert r['greedy']==o['greedy'] and r['dsatur']==o['dsatur'] and r['edges']==o['edges']
    assert r['exact']['count']==o['opt']
    for arm in ('greedy','dsatur','exact'):
        a=r[arm];c=a['colors'];assert len(c)==n and len(set(c))==max(c)==a['count']
        assert all(c[u-1]!=c[v-1] for u,v in e)
    return o
if __name__=='__main__':
    rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==108
    expected=list(itertools.product((5,7,9),(25,50,75),range(1,13)))
    assert [(r['n'],r['density'],r['seed']) for r in rows]==expected
    for r in rows:assert r['edges']==gen(r['n'],r['density'],r['seed']);audit(r)
    totals=dict(total=len(rows),dsaturFewer=sum(r['dsatur']['count']<r['greedy']['count'] for r in rows),dsaturMore=sum(r['dsatur']['count']>r['greedy']['count'] for r in rows),same=sum(r['dsatur']['count']==r['greedy']['count'] for r in rows),greedyOptimal=sum(r['greedy']['count']==r['exact']['count'] for r in rows),dsaturOptimal=sum(r['dsatur']['count']==r['exact']['count'] for r in rows))
    assert json.loads((p/'evidence/experiment-summary.txt').read_text())==totals
    all_e=list(itertools.combinations(range(1,6),2))
    extra=[(5,[x for i,x in enumerate(all_e) if bits>>i&1]) for bits in range(1<<len(all_e))]
    extra.extend((9,gen(9,d,s)) for d in (0,10,30,50,70,90,100) for s in (0,1,1234,4294967295))
    extra.extend([(1,[]),(9,[[1,2],[2,1],[2,3],[1,2]])])
    # Batch to limit audit memory, full outputs contain exact candidate steps.
    for k in range(0,len(extra),128):
        result=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(extra[k:k+128])+'.map(x=>m.solve(...x))))')
        for r in result:audit(r)
    print('PASS',sha(p),'108 seeded archive cases, all 1024 simple 5-vertex graphs, 30 extra edge/seed boundaries, exact independent-set subset DP optimum and both greedy traces',totals)
