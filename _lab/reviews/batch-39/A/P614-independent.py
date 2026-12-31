from common import *
import itertools
N=7;special={0,6,24,42,48};corners=special-{24}
coords=[(i%N,i//N) for i in range(N*N)]
adj={i:[j for j in range(N*N) if abs(coords[i][0]-coords[j][0])+abs(coords[i][1]-coords[j][1])==1] for i in range(N*N)}
# Precompute rook move path sets and sandwich midpoint triples.
routes={};capture={}
for i,(x,y) in enumerate(coords):
 routes[i]=[];capture[i]=[]
 for j,(u,v) in enumerate(coords):
  if i==j or x!=u and y!=v:continue
  dx,dy=(u>x)-(u<x),(v>y)-(v<y);dist=abs(x-u)+abs(y-v);path=[(y+k*dy)*N+x+k*dx for k in range(1,dist+1)]
  routes[i].append((j,path))
  if dist==2:capture[i].append((path[0],j))
def start():
 b=[0]*49
 for i in [3,10,21,22,26,27,38,45]:b[i]=1
 for i in [17,23,25,31]:b[i]=2
 b[24]=3
 return dict(b=b,turn=1,win=0,why='',quiet=0,seen={''.join(map(str,b))+'1':1})
def side(v):return min(v,2)
def moves(s):
 if s['win']:return []
 b=s['b'];return sorted([i,j] for i,v in enumerate(b) if side(v)==s['turn'] for j,path in routes[i] if not any(b[k] for k in path) and (v==3 or j not in special))
def play(s,i,j):
 if [i,j] not in moves(s):return None
 n={**s,'b':s['b'].copy(),'seen':s['seen'].copy()};b=n['b'];v=b[i];b[i]=0;b[j]=v;t=s['turn']
 if v==3 and j in corners:n.update(win=2,why='国王抵达角落');return n
 captured=[]
 for p,q in capture[j]:
  if b[p] in [1,2] and b[p]!=t and (side(b[q])==t or b[q]==0 and q in special):captured.append(p)
 for p in captured:b[p]=0
 if t==1:
  k=b.index(3)
  if all(b[q]==1 or not b[q] and q in special for q in adj[k]):
   b[k]=0;n.update(win=1,why='国王被四面围困（边界减少所需方向）');return n
 n.update(quiet=0 if captured else s['quiet']+1,turn=3-t)
 if not moves(n):n.update(win=t,why='对手无合法步');return n
 key=''.join(map(str,b))+str(n['turn']);n['seen'][key]=n['seen'].get(key,0)+1
 if n['quiet']>=80 or n['seen'][key]>=3:n.update(win=3,why='80步无吃子' if n['quiet']>=80 else '三次重复局面')
 return n
def scenarios():
 rng=random.Random(614);samples=[];replays={};stats={};cap=0
 for _ in range(35):
  s=start();path=[]
  for k in range(220):
   ms=moves(s);assert ms;i,j=rng.choice(ms);samples.append([s,i,j]);path.append([i,j]);n=play(s,i,j);cap+=sum(x>0 for x in s['b'])-sum(x>0 for x in n['b']);s=n
   if s['win']:
    key=(s['win'],s['why']);stats[key]=stats.get(key,0)+1
    if key not in replays or len(path)<len(replays[key]):replays[key]=path
    break
 return samples,replays,stats,cap
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='43c26507b709a93477fcf22e2fdac851ca60397197372cd668beda44ed213802';samples,replays,stats,cap=scenarios();count=0
 for off in range(0,len(samples),100):
  ch=samples[off:off+100];got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(ch)+'.map(([s,i,j])=>[M.moves(s),M.play(s,i,j)])))')
  for (s,i,j),(m,t) in zip(ch,got):assert sorted(m)==moves(s) and t==play(s,i,j);count+=1
 print('PASS independent rook paths and midpoint captures',count,'states, captures incl kings',cap,'endings',stats)
 Path(__file__).with_name('P614-replays.json').write_text(json.dumps([dict(win=k[0],reason=k[1],path=v) for k,v in replays.items()]))
