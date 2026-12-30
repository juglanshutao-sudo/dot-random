import sys,json,random,collections,itertools
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def initial():return dict(p=[22,2],turn=0,stock=[4,4],walls=[])
E={tuple(sorted((i,j))) for i in range(25) for j in range(25) if abs(i//5-j//5)+abs(i%5-j%5)==1}
def barriers(o,r,c):
    if o=='h':return {(r*5+c,(r+1)*5+c),(r*5+c+1,(r+1)*5+c+1)}
    return {(r*5+c,r*5+c+1),((r+1)*5+c,(r+1)*5+c+1)}
def graph(walls):
    blocked=set().union(*(barriers(w['o'],w['r'],w['c']) for w in walls))
    adj=[set() for i in range(25)]
    for a,b in E-blocked:adj[a].add(b);adj[b].add(a)
    return adj
def distances(adj,goal):
    d={goal*5+c:0 for c in range(5)};q=list(d)
    for u in q:
        for v in adj[u]:
            if v not in d:d[v]=d[u]+1;q.append(v)
    return d
def winner(s):return 1 if s['p'][0]//5==0 else 2 if s['p'][1]//5==4 else 0
def moves(s):
    if winner(s):return []
    t=s['turn'];i=s['p'][t];opp=s['p'][1-t];adj=graph(s['walls']);out=adj[i]-{opp}
    if opp in adj[i]:
        di=opp//5-i//5;dj=opp%5-i%5;r=opp//5+di;c=opp%5+dj;h=5*r+c
        if 0<=r<5 and 0<=c<5 and h in adj[opp]:out.add(h)
        else:out|={j for j in adj[opp] if j!=i and ((j//5==opp//5) if di else (j%5==opp%5))}
    return sorted(out)
def step(s,j):
    if j not in moves(s):return None
    a=s['p'][:];a[s['turn']]=j;return {**s,'p':a,'turn':1-s['turn']}
def legalwall(s,o,r,c):
    if winner(s) or not s['stock'][s['turn']]:return None
    B=barriers(o,r,c)
    for w in s['walls']:
        if B&barriers(w['o'],w['r'],w['c']) or (w['o']!=o and w['r']==r and w['c']==c):return None
    ws=s['walls']+[dict(o=o,r=r,c=c)];adj=graph(ws)
    if s['p'][0] not in distances(adj,0) or s['p'][1] not in distances(adj,4):return None
    stock=s['stock'][:];stock[s['turn']]-=1;return {**s,'walls':ws,'stock':stock,'turn':1-s['turn']}
def walls(s):return [[o,r,c] for o,r,c in itertools.product(('h','v'),range(4),range(4)) if legalwall(s,o,r,c) is not None]
def game(seed):
    rng=random.Random(seed);s=initial();states=[];acts=[]
    for _ in range(32):
        states.append(s)
        if winner(s):break
        W=walls(s);M=moves(s)
        if W and rng.random()<.45:
            a=rng.choice(W);s=legalwall(s,*a);acts.append(['wall',*a])
        else:
            if not M:break
            # favor goalward moves without enforcing them (variation)
            t=s['turn'];M.sort(key=lambda j:abs(j//5-(4 if t else 0)))
            j=M[0] if rng.random()<.7 else rng.choice(M);s=step(s,j);acts.append(['step',j])
    return states,s,acts
if __name__=='__main__':
    states=[];endcounts=collections.Counter()
    for seed in range(64):
        q,s,act=game(seed);states.extend(q);endcounts[winner(s)]+=1
    # Special adjacent/jump, blocked straight with diagonals and path constraints covered by random wall combinations.
    states.extend([dict(p=[12,7],turn=0,stock=[4,4],walls=[]),dict(p=[12,7],turn=0,stock=[3,4],walls=[dict(o='h',r=0,c=1)]),dict(p=[7,2],turn=0,stock=[4,4],walls=[])])
    for i in range(0,len(states),128):
        actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(states[i:i+128])+'.map(s=>{let ws=[];for(let o of ["h","v"])for(let r=0;r<4;r++)for(let c=0;c<4;c++){if(M.wall(s,o,r,c))ws.push([o,r,c])};return {moves:M.moves(s),winner:M.winner(s),walls:ws,dist:[M.route(s.walls,s.p[0],0).length-1,M.route(s.walls,s.p[1],4).length-1]}})))')
        for s,r in zip(states[i:i+128],actual):
            adj=graph(s['walls']);d=[distances(adj,goal)[v] for goal,v in zip((0,4),s['p'])]
            assert r['moves']==moves(s) and r['winner']==winner(s) and r['walls']==walls(s) and r['dist']==d,(s,r,moves(s),walls(s),d)
    print('PASS',sha(p),len(states),'states from64 independent games and jump cases, all 32 wall placements each, exact move sets/route lengths/goal winners',dict(endcounts))
