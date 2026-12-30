import sys,json,itertools,collections
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
E=[(4*y+x,4*y+x+1) for y in range(4) for x in range(3)]+[(4*y+x,4*y+x+4) for y in range(3) for x in range(4)]
C=[[3*y+x,3*(y+1)+x,12+4*y+x,13+4*y+x] for y in range(3) for x in range(3)]
def single(b):
    adj=collections.defaultdict(list)
    for i,v in enumerate(b):
        if v:
            u,w=E[i];adj[u].append(w);adj[w].append(u)
    if not adj or any(len(v)!=2 for v in adj.values()):return False
    start=min(adj);prev=None;u=start;count=0
    while True:
        count+=1
        v=next(x for x in adj[u] if x!=prev);prev,u=u,v
        if u==start:return count==len(adj)
        assert count<=len(adj)
def cycles():
    # Enumerate horizontal edge masks; parity fixes all vertical edges by top-down sweep.
    out=[]
    for h in range(1<<12):
        b=[(h>>i)&1 for i in range(12)]+[0]*12;ok=True
        for row in range(4):
            for col in range(4):
                left=b[3*row+col-1] if col>0 else 0;right=b[3*row+col] if col<3 else 0
                up=b[12+4*(row-1)+col] if row>0 else 0
                parity=(left+right+up)%2
                if row<3:b[12+4*row+col]=parity
                elif parity:ok=False
        if ok and single(b):out.append(b)
    return out
def counts(b):return [sum(b[j] for j in c) for c in C]
def solve(x,loops):
    return [b for b in loops if all(counts(b)[int(i)]==v for i,v in x['clues'].items())]
if __name__=='__main__':
    loops=cycles();assert len(loops)==213
    R=json.loads((p/'puzzles.json').read_text());assert len(R)==4
    for x in R:assert solve(x,loops)==[x['solution']]
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify(M.cycles()))')
    assert sorted(actual)==sorted(loops)
    extra=[[int(i in z) for i in range(24)] for z in [[],list(range(24)),[0,3,12,13,8,11,22,23],[0,1,3,4,12,14]]]
    assert candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>M.loop(x))))')==[single(b) for b in extra]
    print('PASS',sha(p),'4096 horizontal parity sweeps, exact complete',len(loops),'single loop sets, four unique independent solutions and disjoint/branching/empty examples')
