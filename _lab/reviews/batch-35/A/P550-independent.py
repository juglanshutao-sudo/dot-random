from common import *
import itertools
# Build graph once by unordered geometric adjacency, then jump when aligned edges share midpoint.
edges=set()
for i,j in itertools.combinations(range(25),2):
 x,y=i%5,i//5;u,v=j%5,j//5
 if abs(x-u)+abs(y-v)==1 or (abs(x-u)==abs(y-v)==1 and (x+y)%2==0): edges.add((i,j));edges.add((j,i))
jumps=[]
for i,k in itertools.permutations(range(25),2):
 x,y=i%5,i//5;u,v=k%5,k//5
 if (x+u)%2 or (y+v)%2:continue
 j=(y+v)//2*5+(x+u)//2
 if (i,j) in edges and (j,k) in edges:jumps.append((i,k,j))
def start():
 b=[1]*12+[0]+[2]*12
 return dict(b=b,turn=1,forced=-1,win=0,reason='',seen={''.join(map(str,b))+'1':1})
def caps(s,only=-1):
 b=s['b'];return sorted([i,k,j] for i,k,j in jumps if b[i]==s['turn'] and b[j]==3-s['turn'] and not b[k] and (only<0 or i==only))
def moves(s):
 if s['win']:return []
 c=caps(s,s['forced'])
 if c or s['forced']>=0:return c
 b=s['b'];return sorted([i,j,-1] for i,j in edges if b[i]==s['turn'] and not b[j])
def play(s,i,j):
 m=next((v for v in moves(s) if v[:2]==[i,j]),None)
 if m is None:return None
 b=s['b'].copy();b[j]=b[i];b[i]=0
 if m[2]>=0:b[m[2]]=0
 n={**s,'b':b,'seen':dict(s['seen'])}
 if 3-s['turn'] not in b:n.update(win=s['turn'],reason='吃尽对方');return n
 if m[2]>=0 and caps(n,j):n['forced']=j;return n
 n.update(turn=3-s['turn'],forced=-1)
 if not moves(n):n.update(win=s['turn'],reason='对方无合法步');return n
 key=''.join(map(str,b))+str(n['turn']);n['seen'][key]=n['seen'].get(key,0)+1
 if n['seen'][key]>=3:n.update(win=3,reason='三次重复局面')
 return n
def scenarios():
 rng=random.Random(550);samples=[];replays={};stats={};forced=0
 for k in range(70):
  s=start();path=[]
  for _ in range(220):
   opts=moves(s);assert opts
   i,j,m=rng.choice(opts);samples.append([s,i,j]);path.append([i,j]);s=play(s,i,j)
   forced+=s['forced']>=0 and not s['win']
   if s['win']:
    key=(s['win'],s['reason']);stats[key]=stats.get(key,0)+1
    if key not in replays or len(path)<len(replays[key]):replays[key]=path
    break
 return samples,replays,stats,forced
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='ebc239b0806efb586a5559ce48e7c4cad814d789bcb2311240363ac1e842ec7a'
 samples,replays,stats,forced=scenarios(); n=0
 # Batch to avoid OS stdin size and enormous parse payload.
 for q in range(0,len(samples),300):
  chunk=samples[q:q+300];got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(chunk)+'.map(([s,i,j])=>[M.moves(s),M.play(s,i,j)])))')
  for (s,i,j),(m,t) in zip(chunk,got):assert sorted(m)==moves(s) and t==play(s,i,j);n+=1
 assert forced>0
 print('PASS',n,'actual graph states full move/transition oracle, forced continuations',forced,'endings',stats)
 Path(__file__).with_name('P550-replays.json').write_text(json.dumps([dict(win=k[0],reason=k[1],path=v) for k,v in replays.items()]))
