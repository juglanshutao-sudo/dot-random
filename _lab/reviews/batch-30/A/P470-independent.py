import sys,json,random,collections
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
INIT=[-1 if i in (1,3) else 1 if i in (21,23) else 0 for i in range(25)]
def rays(b,i):
    r=[]
    for j,v in enumerate(b):
        if v or j==i:continue
        dx=j%5-i%5;dy=j//5-i//5
        if dx*dy and abs(dx)!=abs(dy):continue
        d=max(abs(dx),abs(dy));step=(j-i)//d
        if all(b[i+k*step]==0 for k in range(1,d+1)):r.append(j)
    return r
def sources(b,t):return [i for i,v in enumerate(b) if v==t and rays(b,i)]
def winner(b,t):return 0 if sources(b,t) else -t
def move(b,t,i,j):
    if i<0 or i>=25 or b[i]!=t or j not in rays(b,i):return None
    a=b[:];a[i]=0;a[j]=t;return a
def apply(b,t,i,j,h):
    a=move(b,t,i,j)
    if a is None or h not in rays(a,j):return None
    a[h]=2;return a
def game(seed):
    r=random.Random(seed);b=INIT[:];t=1;steps=[]
    while not winner(b,t):
        i=r.choice(sources(b,t));j=r.choice(rays(b,i));c=move(b,t,i,j);h=r.choice(rays(c,j))
        steps.append((b,t,i,j,h));a=apply(b,t,i,j,h);assert a.count(2)==b.count(2)+1
        b=a;t=-t;assert len(steps)<=21
    return steps,b,t
if __name__=='__main__':
    cases=[];wins=collections.Counter();old=0
    for seed in range(140):
        steps,b,t=game(seed);cases.extend(steps);cases.append((b,t,-1,-1,-1));wins[winner(b,t)]+=1;old+=sum(i==h for b,t,i,j,h in steps)
    for k in range(0,len(cases),128):
        data=candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(cases[k:k+128])+'.map(([b,t,i,j,h])=>({sources:m.sources(b,t),winner:m.winner(b,t),rays:Array.from({length:25},(_,v)=>m.rays(b,v)),moved:m.move(b,t,i,j),applied:m.apply(b,t,i,j,h)}))))')
        for (b,t,i,j,h),x in zip(cases[k:k+128],data):
            assert x['sources']==sources(b,t) and x['winner']==winner(b,t)
            assert [sorted(v) for v in x['rays']]==[rays(b,j) for j in range(25)]
            assert x['moved']==move(b,t,i,j) and x['applied']==apply(b,t,i,j,h)
    print('PASS',sha(p),'140 independently seeded complete games',len(cases),'positions plus 25 ray sets each; origin blocks',old,'wins',dict(wins),'exact moves/sources/terminal/board/monotonic block count')
