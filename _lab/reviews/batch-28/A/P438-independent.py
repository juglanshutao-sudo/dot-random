import sys,random,json
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
INIT=[-1]*10+[0]*5+[1]*10
def moves(b,t):
    # Exhaustive origin-destination coordinate relationship, not directional enumeration.
    return [(i,j) for i in range(25) for j in range(25) if b[i]==t and b[j]!=t and (i//5-j//5)==t and abs(i%5-j%5)<=1 and (i%5!=j%5 or b[j]==0)]
def end(b,t):
    if any(x==1 for x in b[:5]) or -1 not in b:return 1
    if any(x==-1 for x in b[-5:]) or 1 not in b:return -1
    return -t if not moves(b,t) else 0
def potential(b):return sum((i//5 if x==1 else 4-i//5) for i,x in enumerate(b) if x)
def apply(b,t,i,j):
    a=b[:];a[i]=0;a[j]=t;return a
def game(seed):
    b=INIT[:];t=1;rng=random.Random(seed);steps=[]
    while not end(b,t):
        i,j=rng.choice(moves(b,t));steps.append((b,t,i,j));a=apply(b,t,i,j)
        assert potential(a)<potential(b);b=a;t=-t
    return steps,b,t
if __name__=='__main__':
    cases=[];wins={-1:0,1:0};captures=0
    for k in range(160):
        steps,b,t=game(k);cases.extend((a,t,i,j) for a,t,i,j in steps)
        captures+=sum(a[j]==-t for a,t,i,j in steps);cases.append((b,t,0,0));wins[end(b,t)]+=1
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(([b,t,i,j])=>({moves:M.moves(b,t),winner:M.winner(b,t),play:M.play(b,t,i,j)}))))')
    for (b,t,i,j),r in zip(cases,actual):
        assert sorted(map(tuple,r['moves']))==moves(b,t)
        assert r['winner']==end(b,t)
        assert r['play']==(None if end(b,t) else apply(b,t,i,j))
    print('PASS',sha(p),'160 complete independent games,',len(cases),'states, captures',captures,'wins',wins,'legal set, terminal and transition exact, potential strictly decreases')
