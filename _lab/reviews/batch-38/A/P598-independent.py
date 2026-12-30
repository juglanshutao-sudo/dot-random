from common import *
import itertools
coords=[(i%5,i//5) for i in range(25)]
adj=[[] for _ in coords]
for i,j in itertools.combinations(range(25),2):
 x,y=coords[i];u,v=coords[j]
 if abs(x-u)+abs(y-v)==1 or (abs(x-u)==abs(y-v)==1 and (x+y)%2==0):adj[i].append(j);adj[j].append(i)
# Precompute ordered approach/withdraw enemy ray: points collinear with move vector, in strict nearest order, excluding endpoint.
rays={}
for i in range(25):
 for j in adj[i]:
  x,y=coords[i];u,v=coords[j];dx,dy=u-x,v-y
  for kind,sx,sy,sign in [('A',u,v,1),('W',x,y,-1)]:
   seq=[]
   for k,(a,b) in enumerate(coords):
    X,Y=a-sx,b-sy
    if X*dy==Y*dx and sign*(X*dx+Y*dy)>0:seq.append((abs(X)+abs(Y),k))
   rays[i,j,kind]=[k for _,k in sorted(seq)]
def start():
 b=[1]*10+[2,1,0,2,1]+[2]*10
 return dict(b=b,turn=1,chain=-1,vis=[],dir='',win=0,why='',quiet=0,seen={''.join(map(str,b))+'1':1})
def raw(s):
 cs=[];pl=[];b=s['b'];t=s['turn']
 for i in range(25):
  if b[i]!=t or s['chain']>=0 and i!=s['chain']:continue
  for j in adj[i]:
   dx=coords[j][0]-coords[i][0];dy=coords[j][1]-coords[i][1];key=f'{dx},{dy}'
   if b[j] or s['chain']>=0 and (j in s['vis'] or key==s['dir']):continue
   pl.append([i,j,'P',[]])
   for k in ['A','W']:
    victims=[]
    for u in rays[i,j,k]:
     if b[u]!=3-t:break
     victims.append(u)
    if victims:cs.append([i,j,k,victims])
 return sorted(cs),sorted(pl)
def moves(s):
 if s['win']:return []
 cap,plain=raw(s);return sorted(cap+[[-1,-1,'E',[]]]) if s['chain']>=0 else cap or plain
def end(n):
 old=n['turn'];n.update(chain=-1,vis=[],dir='',turn=3-old)
 if n['turn'] not in n['b'] or not moves(n):n.update(win=old,why='对手无棋或无合法步');return n
 key=''.join(map(str,n['b']))+str(n['turn']);n['seen'][key]=n['seen'].get(key,0)+1
 if n['quiet']>=60 or n['seen'][key]>=3:n.update(win=3,why='60步未吃' if n['quiet']>=60 else '三次完整局面重复')
 return n
def play(s,i,j,k):
 m=next((v for v in moves(s) if v[:3]==[i,j,k]),None)
 if m is None:return None
 n={**s,'b':s['b'].copy(),'seen':s['seen'].copy()};b=n['b']
 if k=='E':return end(n)
 b[i]=0;b[j]=s['turn']
 for u in m[3]:b[u]=0
 n['quiet']=0 if m[3] else s['quiet']+1
 if 3-s['turn'] not in b:n.update(win=s['turn'],why='吃尽对方');return n
 if m[3]:
  x,y=coords[i];u,v=coords[j];n.update(chain=j,dir=f'{u-x},{v-y}',vis=(s['vis'] if s['chain']>=0 else [i])+[j])
  if raw(n)[0]:return n
 return end(n)
def scenarios():
 rng=random.Random(598);samples=[];replays={};stats={};counts=dict(A=0,W=0,E=0,P=0,amb=0)
 for _ in range(55):
  s=start();path=[]
  for k in range(210):
   opts=moves(s);assert opts
   i,j,k,m=rng.choice(opts);samples.append([s,i,j,k]);path.append([i,j,k]);counts[k]+=1;counts['amb']+=sum(x[:2]==[i,j] for x in opts)>1
   s=play(s,i,j,k)
   if s['win']:
    key=(s['win'],s['why']);stats[key]=stats.get(key,0)+1
    if key not in replays or len(path)<len(replays[key]):replays[key]=path
    break
 return samples,replays,stats,counts
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='0948d3f8b8213184ec902750c698a68f1c37ee3307b1b253129dc947d9881b39'
 samples,replays,stats,counts=scenarios();n=0
 for q in range(0,len(samples),250):
  chunk=samples[q:q+250];got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(chunk)+'.map(([s,i,j,k])=>[M.moves(s),M.play(s,i,j,k)])))')
  for (s,i,j,k),(m,t) in zip(chunk,got):assert sorted(m)==moves(s) and t==play(s,i,j,k);n+=1
 print('PASS',n,'states independent graph and directional ray captures',counts,'endings',stats)
 Path(__file__).with_name('P598-replays.json').write_text(json.dumps([dict(win=k[0],reason=k[1],path=v) for k,v in replays.items()]))
