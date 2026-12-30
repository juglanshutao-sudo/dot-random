import sys,json,random,collections
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def initial():return dict(board=[1 if (i//6+i%6)%2==0 else -1 for i in range(36)],turn=1,phase=0)
def adjacent(i,j):return abs(i//6-j//6)+abs(i%6-j%6)==1
def legal(s):
    b,t,phase=s['board'],s['turn'],s['phase'];r=[]
    if phase<2:
        opts=[i for i in range(36) if b[i]==t and ((i in (0,14,21,35)) if phase==0 else adjacent(i,b.index(0)))]
        return [dict(from_=None,to=i,captured=[i]) for i in opts]
    for i,v in enumerate(b):
        if v!=t:continue
        for j,z in enumerate(b):
            if z!=0:continue
            dx=j%6-i%6;dy=j//6-i//6
            if dx and dy or abs(dx+dy) not in (2,4):continue
            d=abs(dx+dy);step=(j-i)//d
            if all(b[i+k*step]==(-t if k%2==1 else 0) for k in range(1,d+1)):
                r.append(dict(from_=i,to=j,captured=[i+k*step for k in range(1,d,2)]))
    return r
def tojs(m):return {'from':m['from_'],'to':m['to'],'captured':m['captured']}
def end(s):return -s['turn'] if s['phase']==2 and not legal(s) else 0
def apply(s,m):
    b=s['board'][:]
    for i in m['captured']:b[i]=0
    if m['from_'] is not None:b[m['from_']]=0;b[m['to']]=s['turn']
    return dict(board=b,turn=-s['turn'],phase=min(s['phase']+1,2))
def game(seed):
    rng=random.Random(seed);s=initial();steps=[]
    while not end(s):
        m=rng.choice(legal(s));steps.append((s,m));z=apply(s,m)
        assert sum(x!=0 for x in s['board'])-sum(x!=0 for x in z['board'])==len(m['captured'])
        s=z
        assert len(steps)<=36
    return steps,s
if __name__=='__main__':
    cases=[];wins=collections.Counter();doubles=0
    for k in range(160):
        steps,s=game(k);cases.extend((s,tojs(m)) for s,m in steps)
        doubles+=sum(len(m['captured'])==2 for s,m in steps)
        cases.append((s,{'from':None,'to':0,'captured':[]}));wins[end(s)]+=1
    data=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(([s,m])=>({legal:M.legal(s),win:M.winner(s),next:M.apply(s,m)}))))')
    key=lambda x:(-1 if x['from'] is None else x['from'],x['to'])
    for (s,m),r in zip(cases,data):
        expected=sorted(map(tojs,legal(s)),key=key)
        assert sorted(r['legal'],key=key)==expected
        assert r['win']==end(s)
        assert r['next']==(None if end(s) else apply(s,dict(from_=m['from'],to=m['to'],captured=m['captured'])))
    print('PASS',sha(p),'160 complete independently seeded games,',len(cases),'states, multi jumps',doubles,'wins',dict(wins),'exact legal sets/win/transitions/monotonic stone count')
