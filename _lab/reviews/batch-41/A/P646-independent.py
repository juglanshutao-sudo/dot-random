from common import *
import itertools
N=9;coords=[(i%9,i//9) for i in range(81)]
# Precompute capture rays (axis order matches documented directional order for captured array)
caps={i:[] for i in range(81)};lines={i:[] for i in range(81)}
for i,(x,y) in enumerate(coords):
 for dx,dy in [(1,0),(0,1),(1,1),(1,-1)]:
  for sign in [-1,1]:
   pts=[(x+k*dx*sign,y+k*dy*sign) for k in [1,2,3]]
   if all(0<=a<N and 0<=b<N for a,b in pts):caps[i].append(tuple(b*N+a for a,b in pts))
  # enumerate every segment of exactly 5 containing last point (overlines naturally included)
  for off in range(5):
   pts=[(x+(k-off)*dx,y+(k-off)*dy) for k in range(5)]
   if all(0<=a<N and 0<=b<N for a,b in pts):lines[i].append([b*N+a for a,b in pts])
def start():return dict(b=[0]*81,turn=1,pairs=[0,0,0],win=0,why='',last=-1,captured=[],steps=0)
def moves(s):return [] if s['win'] else [40] if s['steps']==0 else [i for i,v in enumerate(s['b']) if not v]
def play(s,i):
 if i not in moves(s):return None
 b=s['b'].copy();t=s['turn'];b[i]=t;victims=[]
 for a,c,z in caps[i]:
  if b[a]==b[c]==3-t and b[z]==t:victims.extend([a,c])
 for p in victims:b[p]=0
 pairs=s['pairs'].copy();pairs[t]+=len(victims)//2;n={**s,'b':b,'pairs':pairs,'last':i,'captured':victims,'steps':s['steps']+1}
 if pairs[t]>=5:n.update(win=t,why='夹满五对')
 elif any(all(b[j]==t for j in line) for line in lines[i]):n.update(win=t,why='连成五子或更多')
 elif all(b):n.update(win=3,why='棋盘已满')
 else:n['turn']=3-t
 return n
def scenarios():
 rng=random.Random(646);samples=[];rep={};stats={};pairs=0
 for k in range(55):
  s=start();path=[]
  for _ in range(155):
   i=rng.choice(moves(s));samples.append([s,i]);path.append(i);n=play(s,i);pairs+=len(n['captured'])//2;s=n
   if s['win']:
    key=(s['win'],s['why']);stats[key]=stats.get(key,0)+1
    if key not in rep or len(path)<len(rep[key]):rep[key]=path
    break
 return samples,rep,stats,pairs
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='3ca318592ca484767f99b3b5ea98ec42d9e6e7bee3dc0e913950f283cd6f3958';samples,rep,stats,pairs=scenarios();count=0
 # synthetic board: last center simultaneously captures horizontal left and vertical down pairs; 3 prior captures gives five.
 s=start();s['steps']=12;s['pairs']=[0,3,0];s['b'][39]=s['b'][38]=s['b'][49]=s['b'][58]=2;s['b'][37]=s['b'][67]=1
 assert play(s,40)['win']==1 and play(s,40)['pairs'][1]==5;samples.append([s,40])
 for q in range(0,len(samples),300):
  ch=samples[q:q+300];got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(ch)+'.map(([s,i])=>[M.moves(s),M.play(s,i)])))')
  for (s,i),(a,b) in zip(ch,got):assert a==moves(s) and b==play(s,i);count+=1
 print('PASS',count,'states precomputed geometric capture/5-length segments,',pairs,'pairs and',stats,'endings; synthetic multi-direction five-pair win')
 Path(__file__).with_name('P646-replays.json').write_text(json.dumps([dict(win=k[0],why=k[1],path=v) for k,v in rep.items()]))
