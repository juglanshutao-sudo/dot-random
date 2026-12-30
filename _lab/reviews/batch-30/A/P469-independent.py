import sys,json,itertools
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
N=16;n=4;FULL=(1<<N)-1
masks=[sum(1<<j for j in range(N) if abs(i//n-j//n)+abs(i%n-j%n)==1) for i in range(N)]
border=sum(1<<i for i in range(N) if i//n in (0,n-1) or i%n in (0,n-1))
def flood(S,start):
    reached=S&start
    while True:
        z=reached
        for i in range(N):
            if reached>>i&1:z|=masks[i]&S
        if z==reached:return reached
        reached=z
def top(b):
    B=sum(1<<i for i,v in enumerate(b) if v);W=FULL^B
    return bool(W and flood(W,W&-W)==W and flood(B,border)==B)
def sight(b,i):
    row,col=divmod(i,n)
    left=max([c for c in range(col) if b[row*n+c]]+[-1])
    right=min([c for c in range(col+1,n) if b[row*n+c]]+[n])
    up=max([r for r in range(row) if b[r*n+col]]+[-1])
    down=min([r for r in range(row+1,n) if b[r*n+col]]+[n])
    return right-left-1+down-up-1-1
def solve(puz):
    c={int(i):v for i,v in puz['clues'].items()};free=[i for i in range(N) if i not in c];out=[]
    for a in itertools.product((0,1),repeat=len(free)):
        b=[0]*N
        for i,v in zip(free,a):b[i]=v
        if top(b) and all(sight(b,i)==v for i,v in c.items()):out.append(b)
    return out
if __name__=='__main__':
    P=json.loads((p/'puzzles.json').read_text());assert len(P)==4
    expected=[solve(x) for x in P];assert expected==[[x['solution']] for x in P]
    actual=candidate(p,'const M=require("./core.js"),P=require("./puzzles.json");console.log(JSON.stringify(P.map(x=>M.solve(x))))')
    assert actual==expected
    # Exhaust every 4x4 binary topology; each clue's line-of-sight formula compared on sampled boards.
    got=candidate(p,'const M=require("./core.js");console.log(JSON.stringify(Array.from({length:65536},(_,m)=>M.topology(Array.from({length:16},(_,i)=>m>>i&1),4))))')
    assert len(got)==65536
    for m,v in enumerate(got):assert v==top([(m>>i)&1 for i in range(16)])
    test=[([(m>>i)&1 for i in range(16)],i) for m in range(0,65536,257) for i in range(16) if not(m>>i&1)]
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(test)+'.map(([b,i])=>M.view({n:4},b,i))))')
    assert actual==[sight(b,i) for b,i in test]
    print('PASS',sha(p),'four unique exact puzzles 4×2048 assignments, all65536 topology maps and',len(test),'white visibility checks via blocking extrema')
