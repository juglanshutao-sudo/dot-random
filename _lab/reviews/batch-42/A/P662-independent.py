from common import *
from collections import Counter
from itertools import combinations
p=Path(sys.argv[1]).resolve(); assert sha(p)=='d0c7e9e593b1b88ff6ff1ad4c66d5bc4c6305f625cf8bb7aa253a0c1a160e381'
vertices=[(i%5,i//5)for i in range(25)]
edges=[set()for _ in vertices]
for i,j in combinations(range(25),2):
    x,y=vertices[i];u,v=vertices[j];dx,dy=abs(u-x),abs(v-y)
    if dx+dy==1 or dx==dy==1 and (x+y)%2==0:edges[i].add(j);edges[j].add(i)
def start():return dict(b=[1 if i in [0,4,20,24] else 0 for i in range(25)],turn=2,reserve=20,taken=0,win=0,why='',quiet=0,seen={})
def moves(s):
    if s['win']:return []
    b=s['b'];side=s['turn']
    if side==2 and s['reserve']:return [(-1,i,-1)for i,x in enumerate(b)if not x]
    out=[]
    for i,v in enumerate(b):
        if v!=side:continue
        x,y=vertices[i]
        for j in edges[i]:
            if b[j]==0:out.append((i,j,-1))
            elif side==1 and b[j]==2:
                for k in edges[j]:
                    if b[k]==0 and all(2*b0==a+c for a,b0,c in zip(vertices[i],vertices[j],vertices[k])):out.append((i,k,j))
    return sorted(out)
def play(s,move):
    i,j,k=move;n={**s,'b':s['b'][:],'seen':s['seen'].copy()}
    if i<0:n['reserve']-=1
    else:n['b'][i]=0
    n['b'][j]=s['turn']
    if k>=0:
        n['b'][k]=0;n['taken']+=1
        if n['taken']==5:n['win']=1;n['why']='老虎捕获五羊';return n
    n['turn']=3-s['turn']
    if not moves(n):n['win']=s['turn'];n['why']='四虎均被困' if n['turn']==1 else '羊无合法移动';return n
    if not n['reserve']:
        n['quiet']=0 if k>=0 or i<0 else s['quiet']+1
        key=''.join(map(str,n['b']))+str(n['turn']);n['seen'][key]=n['seen'].get(key,0)+1
        if n['seen'][key]>=3 or n['quiet']>=60:n['win']=3;n['why']='三次重复' if n['seen'][key]>=3 else '60步无捕'
    return n
def tests():
    rng=random.Random(662);states=[];replays={};counts=Counter()
    for game in range(64):
        s=start();path=[]
        for step in range(250):
            a=moves(s)
            if not a:break
            captures=[m for m in a if m[2]>=0]
            # Vary strategies, captures preferred in half games.
            if s['turn']==2 and game%2:
                variants=[(q,play(s,q))for q in a]
                scores=[]
                for q,n in variants:
                    b=moves(n)
                    scores.append(-10000 if n['win']==2 else 100*sum(k>=0 for _,_,k in b)+len(b))
                best=min(scores);q,n=rng.choice([pair for pair,score in zip(variants,scores)if score==best])
            else:
                q=rng.choice(captures if captures and game%2==0 else a);n=play(s,q)
            states.append([s,q,n]);counts['capture']+=q[2]>=0;path.append([q,n]);s=n
            if s['win']:
                counts[str(s['win'])]+=1
                if str(s['win']) not in replays or len(path)<len(replays[str(s['win'])]):replays[str(s['win'])]=path
                break
    # list actual state comparisons in smaller chunks
    for offset in range(0,len(states),150):
        part=states[offset:offset+150];actual=candidate(p,'const B=require("./core");console.log(JSON.stringify('+json.dumps(part)+'.map(([s,q,n])=>[B.moves(s),B.play(s,q[0],q[1])])))')
        for (s,q,n),(a,b) in zip(part,actual):
            assert sorted(map(tuple,a))==moves(s) and b==n,(s,q,n,b)
    assert '1' in replays
    (Path(__file__).with_name('P662-replays.json')).write_text(json.dumps(replays))
    print('PASS',len(states),'reachable states and transitions;',counts,'terminal replay lengths',{k:len(v)for k,v in replays.items()})
if __name__=='__main__':tests()
