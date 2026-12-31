from common import *
from itertools import combinations
p=Path(sys.argv[1]).resolve(); assert sha(p)=='164f89ee35b5512eeece9cff2b2b96a9dc8a4f52bfacfbfc2a27041f089a1eb8'
levels=json.loads((p/'levels.json').read_text())
edges=[(i,j)for i,j in combinations(range(16),2)if abs(i%4-j%4)+abs(i//4-j//4)==1]
adj=[{j if i==a else a for a,j in edges if i in(a,j)}for i in range(16)]
def ref(l,mask):
    b={i for i in range(16)if mask>>i&1};w=set(range(16))-b
    if any(i in b for i,d in l['clues']):return False
    if any(i in b and j in b for i,j in edges):return False
    for i,d in l['clues']:
        cand={j for j in range(16)if (j%4==i%4 and abs(j//4-i//4)==d)or(j//4==i//4 and abs(j%4-i%4)==d)}
        if len(cand&b)!=1:return False
    seen={min(w)}
    while True:
        nxt=seen|set.union(*(adj[i]for i in seen))&w
        if nxt==seen:return seen==w
        seen=nxt
def tests():
    actual=candidate(p,'const C=require("./core"),levels='+json.dumps(levels)+';console.log(JSON.stringify(levels.map(l=>Array.from({length:65536},(_,m)=>C.check(l,Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1)).ok))))')
    for l,a in zip(levels,actual):
        e=[ref(l,m)for m in range(65536)];assert e==a
        assert [mask for mask,v in enumerate(e)if v]==[sum(1<<i for i in l['solution'])]
    print('PASS 4 independent unique levels, all 262144 masks exactly agree')
if __name__=='__main__':tests()
