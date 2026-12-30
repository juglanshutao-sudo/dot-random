import sys,json,random,collections,math
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve();N=6
def key(b,t):return ''.join(str(v+1) for v in b)+':'+str(t)
def initial():
    b=[0]*36
    for i in range(1,5):b[i]=b[30+i]=-1;b[6*i]=b[6*i+5]=1
    return dict(board=b,turn=1,end=0,seen={key(b,1):1})
def moves(b,t):
    # Origin/destination exhaustive search; line occupancy from collinearity of all cells.
    out=[]
    for i,v in enumerate(b):
        if v!=t:continue
        x,y=i%6,i//6
        for j,occ in enumerate(b):
            if j==i or occ==t:continue
            dx,dy=j%6-x,j//6-y;d=max(abs(dx),abs(dy))
            if dx and dy and abs(dx)!=abs(dy):continue
            if sum(z!=0 and dx*(k//6-y)==dy*(k%6-x) for k,z in enumerate(b))!=d:continue
            step=(j-i)//d
            if not any(b[i+k*step]==-t for k in range(1,d)):out.append([i,j])
    return out
def connected(b,t):
    S={i for i,v in enumerate(b) if v==t}
    if not S:return False
    q={min(S)}
    while True:
        z=q|{v for v in S if any(max(abs(v//6-u//6),abs(v%6-u%6))<=1 for u in q)}
        if z==q:return z==S
        q=z
def terminal(b):
    a,c=connected(b,1),connected(b,-1)
    if a and c:return 3
    return 1 if a or -1 not in b else -1 if c or 1 not in b else 0
def apply(s,m):
    if s['end']:return None
    opts=moves(s['board'],s['turn'])
    if m is None and opts or m is not None and m not in opts:return None
    b=s['board'][:];t=s['turn']
    if m is not None:i,j=m;b[i]=0;b[j]=t
    seen={**s['seen']};k=key(b,-t);seen[k]=seen.get(k,0)+1
    return dict(board=b,turn=-t,end=terminal(b) or (3 if seen[k]>=3 else 0),seen=seen)
def game(seed):
    rng=random.Random(seed);s=initial();steps=[]
    for k in range(70):
        if s['end']:break
        a=moves(s['board'],s['turn']);m=rng.choice(a) if a else None
        steps.append((s,m));s=apply(s,m)
    return steps,s
def repetition():
    s=initial()
    for a in moves(s['board'],s['turn']):
        t=apply(s,a)
        if t['end']:continue
        for b in moves(t['board'],t['turn']):
            u=apply(t,b)
            if u['end']:continue
            v=apply(u,a[::-1])
            if v is None or v['end']:continue
            z=apply(v,b[::-1])
            if z is not None and z['board']==s['board'] and z['turn']==s['turn'] and not z['end']:
                return [a,b,a[::-1],b[::-1]]*2
    raise AssertionError('No reversible cycle')
if __name__=='__main__':
    cases=[];wins=collections.Counter();caps=passes=0
    for seed in range(70):
        steps,s=game(seed);cases.extend(steps);wins[s['end']]+=1
        caps+=sum(m is not None and bool(x['board'][m[1]]) for x,m in steps);passes+=sum(m is None for x,m in steps)
    q=initial()
    for m in repetition():cases.append((q,m));q=apply(q,m)
    assert q['end']==3 and q['seen'][key(q['board'],q['turn'])]==3
    for k in range(0,len(cases),100):
        actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases[k:k+100])+'.map(([s,m])=>({moves:M.moves(s.board,s.turn),connected:[M.connected(s.board,1),M.connected(s.board,-1)],terminal:M.terminal(s.board),next:M.apply(s,m)}))))')
        for (s,m),r in zip(cases[k:k+100],actual):
            b=s['board'];assert sorted(r['moves'])==moves(b,s['turn']) and r['terminal']==terminal(b)
            assert r['connected']==[connected(b,1),connected(b,-1)] and r['next']==apply(s,m)
    replay=json.loads((p/'evidence/replay.json').read_text());s=initial()
    for m in replay['moves']:s=apply(s,m);assert s is not None
    assert s['end']==replay['end']
    print('PASS',sha(p),len(cases),'states from70 independent games + repetition,',caps,'captures',passes,'passes, terminal distribution',dict(wins),'all sets/state transitions/seen history and saved actual replay exact')
