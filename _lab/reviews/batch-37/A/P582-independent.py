from common import *
import itertools
# Independent board graph from Manhattan distance; capture pattern from midpoint triples.
adj={i:[j for j in range(25) if abs(i//5-j//5)+abs(i%5-j%5)==1] for i in range(25)}
sandwich={i:[] for i in range(25)}
for i in range(25):
 for j in adj[i]:
  for k in adj[j]:
   if k==i or j==12:continue
   if i%5+k%5==2*(j%5) and i//5+k//5==2*(j//5):sandwich[i].append((j,k))
def start():return dict(b=[0]*25,turn=1,place=True,pair=0,chain=-1,win=0,why='',quiet=0,pass_=0)|{'pass':0}
def capture(b,t,i,j):
 c=b.copy();c[i]=0;c[j]=t
 return sorted(u for u,v in sandwich[j] if c[u]==3-t and c[v]==t)
def raw(s,only=-1,cap=False):
 return sorted([i,j] for i,b in enumerate(s['b']) if b==s['turn'] and (only<0 or i==only) for j in adj[i] if not s['b'][j] and (not cap or capture(s['b'],s['turn'],i,j)))
def moves(s):
 if s['win']:return []
 if s['place']:return [[-1,j] for j,b in enumerate(s['b']) if not b and j!=12]
 if s['chain']>=0:return sorted(raw(s,s['chain'],True)+[[-2,-2]])
 return raw(s)
def adjudicate(n,why):
 a,b=n['b'].count(1),n['b'].count(2);n.update(win=1 if a>b else 2 if b>a else 3,why=why);return n
def ensure(n):
 if n['win'] or raw(n):return n
 n['turn']=3-n['turn'];n['pass']+=1
 return n if raw(n) else adjudicate(n,'双方无合法步，按余子数')
def end(n):
 n.update(chain=-1,turn=3-n['turn'])
 return adjudicate(n,'60移动步无吃子，按余子数') if n['quiet']>=60 else ensure(n)
def play(s,i,j):
 if [i,j] not in moves(s):return None
 n={**s,'b':s['b'].copy()};b=n['b'];t=s['turn']
 if i==-1:
  b[j]=t;n['pair']+=1
  if b.count(0)==1:n.update(place=False,pair=0);return ensure(n)
  if n['pair']==2:n.update(turn=3-t,pair=0)
  return n
 if i==-2:return end(n)
 c=capture(b,t,i,j);b[j]=t;b[i]=0
 for k in c:b[k]=0
 n['quiet']=0 if c else n['quiet']+1
 if b.count(3-t)<=1:n.update(win=t,why='对方仅余一枚或无棋');return n
 if c and raw(n,j,True):n['chain']=j;return n
 return end(n)
def scenarios():
 rng=random.Random(582);samples=[];replays={};stats={};chains=passes=0
 for k in range(40):
  s=start();s.pop('pass_');path=[]
  for _ in range(350):
   opts=moves(s);assert opts
   i,j=rng.choice(opts);samples.append([s,i,j]);path.append([i,j]);n=play(s,i,j);chains+=n['chain']>=0 and not n['win'];passes+=n['pass']-s['pass'];s=n
   if s['win']:
    key=(s['win'],s['why']);stats[key]=stats.get(key,0)+1
    if key not in replays or len(path)<len(replays[key]):replays[key]=path
    break
 return samples,replays,stats,chains,passes
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='637bd90d8d02ca634379fdf5952494cdcb459a32594668f315133200c15fc800'
 samples,replays,stats,chains,passes=scenarios();n=0
 for q in range(0,len(samples),300):
  c=samples[q:q+300];got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(c)+'.map(([s,i,j])=>[M.moves(s),M.play(s,i,j)])))')
  for (s,i,j),(a,b) in zip(c,got):assert sorted(a)==moves(s) and b==play(s,i,j);n+=1
 print('PASS',n,'states orthogonal graph/capture patterns, chains',chains,'auto passes',passes,'endings',stats)
 Path(__file__).with_name('P582-replays.json').write_text(json.dumps([dict(win=k[0],reason=k[1],path=v) for k,v in replays.items()]))
