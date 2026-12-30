from common import *
import itertools,math
# Direct Cartesian board construction. Edges connect nearest axis-aligned point on each square AND the side midpoints only; center not a point.
pts=[(x*r,y*r) for r in (3,2,1) for x,y in [(-1,-1),(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0)]]
adj=[[] for _ in pts]
for i,(x,y) in enumerate(pts):
 for dx,dy in ((0,1),(0,-1),(1,0),(-1,0)):
  # horizontal/vertical lines cannot cross center to other spoke, and only square perimeters or middle axes are valid
  cand=[]
  for j,(u,v) in enumerate(pts):
   a,b=u-x,v-y
   if j==i or a*dy!=b*dx or a*dx+b*dy<=0:continue
   same_ring=max(abs(x),abs(y))==max(abs(u),abs(v))
   same_side=x==u and abs(x)==max(abs(x),abs(y)) or y==v and abs(y)==max(abs(x),abs(y))
   spoke=(x==u==0 and y*v>0) or (y==v==0 and x*u>0)
   if (same_ring and same_side) or spoke:cand.append((abs(a)+abs(b),j))
  if cand:adj[i].append(min(cand)[1])
lines=set()
for i,js in enumerate(adj):
 for a,b in itertools.combinations(js,2):
  x,y=pts[i];u,v=pts[a];s,t=pts[b];v1=(u-x,v-y);v2=(s-x,t-y)
  if v1[0]*v2[1]==v1[1]*v2[0] and v1[0]*v2[0]+v1[1]*v2[1]<0:lines.add(tuple(sorted((a,i,b))))
assert len(lines)==16 and sum(map(len,adj))==64
masks=[sum(1<<i for i in q) for q in lines]
def occupancy(b,t):return sum(1<<i for i,v in enumerate(b) if v==t)
def mill(b,i,t):
 m=occupancy(b,t);return any(mm>>i&1 and m&mm==mm for mm in masks)
def start():return dict(b=[0]*24,reserve=[0,9,9],turn=1,capture=False,win=0,reason='',quiet=0,seen={})
def moves(s):
 if s['win']:return []
 t=s['turn'];b=s['b'];mine=[i for i,v in enumerate(b) if v==t];empty=[i for i,v in enumerate(b) if not v]
 if s['capture']:
  opp=[i for i,v in enumerate(b) if v==3-t];eligible=[i for i in opp if not mill(b,i,3-t)]
  return [[-2,i] for i in eligible or opp]
 if s['reserve'][t]:return [[-1,j] for j in empty]
 return sorted([i,j] for i in mine for j in empty if len(mine)==3 or j in adj[i])
def play(s,i,j):
 if [i,j] not in moves(s):return None
 n={**s,'b':s['b'].copy(),'reserve':s['reserve'].copy(),'seen':s['seen'].copy()};t=s['turn'];b=n['b']
 if i==-2:b[j]=0
 else:
  if i==-1:n['reserve'][t]-=1
  else:b[i]=0
  b[j]=t
  if mill(b,j,t) and 3-t in b:n['capture']=True;return n
 n.update(turn=3-t,capture=False)
 total=b.count(3-t)+n['reserve'][3-t]
 if total<3 or not moves(n):
  n.update(win=t,reason='对方不足三枚' if total<3 else '对方无合法移动');return n
 if n['reserve'][1]==n['reserve'][2]==0:
  n['quiet']=0 if i<0 else n['quiet']+1
  key=''.join(map(str,b))+str(n['turn']);n['seen'][key]=n['seen'].get(key,0)+1
  if n['seen'][key]>=3 or n['quiet']>=50:n.update(win=3,reason='三次重复' if n['seen'][key]>=3 else '50回合无吃子')
 return n
def scenarios():
 rng=random.Random(566);samples=[];replays={};stats={};captures=flies=0
 for k in range(40):
  s=start();path=[]
  for _ in range(220):
   opts=moves(s);assert opts
   i,j=rng.choice(opts);samples.append([s,i,j]);path.append([i,j]);captures+=i==-2;flies+=i>=0 and s['b'].count(s['turn'])==3
   s=play(s,i,j)
   if s['win']:
    key=(s['win'],s['reason']);stats[key]=stats.get(key,0)+1
    if key not in replays or len(path)<len(replays[key]):replays[key]=path
    break
 return samples,replays,stats,captures,flies
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='dadb0762df1a41ce160564163daedb52e6e9d7342c9b72fd72207f919092e1c5'
 m=candidate(p,'const M=require("./core");console.log(JSON.stringify([M.adj,M.mills,M.coords]))')
 assert list(map(sorted,m[0]))==list(map(sorted,adj)) and set(tuple(sorted(x)) for x in m[1])==lines and [tuple(x) for x in m[2]]==pts
 samples,replays,stats,caps,flies=scenarios();n=0
 for q in range(0,len(samples),150):
  ch=samples[q:q+150];got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(ch)+'.map(([s,i,j])=>[M.moves(s),M.play(s,i,j)])))')
  for (s,i,j),(mm,ss) in zip(ch,got):assert sorted(mm)==moves(s) and ss==play(s,i,j);n+=1
 print('PASS independent graph',len(lines),'mills,',n,'states captures',caps,'flights',flies,'endings',stats)
 Path(__file__).with_name('P566-replays.json').write_text(json.dumps([dict(win=k[0],reason=k[1],path=v) for k,v in replays.items()]))
