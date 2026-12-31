from common import *
from itertools import combinations,product
p=Path(sys.argv[1]).resolve(); assert sha(p)=='ef04d67332b4c4571981dc93d2aff9de9afa4919bd6bfe42f6d26ac1e486fa0f'
levels=json.loads((p/'levels.json').read_text())
def ref(l,choice):
    if len(choice)!=len(set(choice)) or not all(isinstance(i,int) and 0<=i<16 for i in choice):return False
    S=set(choice)
    if any(sum(l['g'][i]==r for i in S)!=2 for r in set(l['g'])):return False
    edges=[(i,j)for i,j in combinations(S,2) if abs(i//4-j//4)+abs(i%4-j%4)==1]
    return len(edges)*2==len(S) and len({i for pair in edges for i in pair})==len(S)
def solutions(l):
    groups=[[i for i,r in enumerate(l['g'])if r==q]for q in set(l['g'])]
    # independent check connected regions
    for group in groups:
        seen={group[0]}
        while True:
            nxt=seen|{j for j in group for i in seen if abs(i//4-j//4)+abs(i%4-j%4)==1}
            if nxt==seen:break
            seen=nxt
        assert seen==set(group)
    return [sorted(i for pair in picks for i in pair) for picks in product(*(combinations(g,2) for g in groups)) if ref(l,[i for pair in picks for i in pair])]
def tests():
    rng=random.Random(661); cases=[]
    for l in levels:
        s=solutions(l);assert s==[sorted(l['black'])],s
        cases.extend((l,[i for i in range(16)if mask>>i&1])for mask in range(65536))
    # Send cases efficiently by level and all masks, avoid command data bloat.
    result=candidate(p,'const G=require("./core"),levels='+json.dumps(levels)+';console.log(JSON.stringify(levels.map(l=>Array.from({length:65536},(_,m)=>G.valid(l,Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1))))))')
    assert [v for r in result for v in r]==[ref(l,c)for l,c in cases]
    print('PASS',len(levels),'connected unique levels;',len(cases),'all masks independently agreed')
if __name__=='__main__':tests()
