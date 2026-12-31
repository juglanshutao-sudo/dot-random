from common import *
import itertools
N=6;coords=[(i%6,i//6) for i in range(36)];D=[(0,-1),(1,0),(0,1),(-1,0)]
# Explicit undirected arc endpoint graph: each of 8 loops joins two boundary grid points.
arcs={}
for k in (1,2):
 for a,da,b,db,name in [(k,0,6*k,3,'TL'),(5-k,0,5+6*k,1,'TR'),(30+k,2,30-6*k,3,'BL'),(35-k,2,35-6*k,1,'BR')]:
  arcs[a,da]=(b,(db+2)%4,name);arcs[b,db]=(a,(da+2)%4,name)
def step(i,d):
 x,y=coords[i];dx,dy=D[d];a=x+dx;b=y+dy
 if 0<=a<6 and 0<=b<6:return (b*6+a,d,0,None)
 if (i,d) in arcs:
  q,k,c=arcs[i,d];return (q,k,1,c)
 return None
# Unblocked directed track orbit once; occupied endpoints then stop at first encountered piece, excluding moving origin.
tracks={}
for i in range(36):
 for d in range(4):
  seen=set();path=[];p=i;k=d;loops=0;routes0=[]
  while (p,k) not in seen:
   seen.add((p,k));q=step(p,k)
   if q is None:break
   j,dir,arc,name=q;loops+=arc;path.append([p,j,name]);routes0.append((j,loops,path.copy()));p=j;k=dir
  tracks[i,d]=routes0
def start():
 b=[1]*12+[0]*12+[2]*12;return dict(b=b,turn=1,win=0,why='',quiet=0,seen={''.join(map(str,b))+'1':1},last=None)
def moves(s):
 if s['win']:return []
 result={};b=s['b'];t=s['turn']
 for i,(x,y) in enumerate(coords):
  if b[i]!=t:continue
  for j,(a,v) in enumerate(coords):
   if i!=j and max(abs(x-a),abs(y-v))==1 and not b[j]:result[i,j]=[i,j,0,[[i,j,None]]]
  for d in range(4):
   for j,k,path in tracks[i,d]:
    if i==j:continue
    if b[j]:
     old=result.get((i,j))
     if k and b[j]==3-t and (old is None or len(path)<len(old[3])):result[i,j]=[i,j,k,path]
     break
 return sorted(result.values())
def play(s,i,j):
 m=next((q for q in moves(s) if q[:2]==[i,j]),None)
 if m is None:return None
 b=s['b'].copy();b[i]=0;b[j]=s['turn'];n={**s,'b':b,'last':m,'seen':s['seen'].copy(),'turn':3-s['turn'],'quiet':0 if m[2] else s['quiet']+1}
 if n['turn'] not in b or not moves(n):n.update(win=s['turn'],why='对方无棋或无合法步');return n
 key=''.join(map(str,b))+str(n['turn']);n['seen'][key]=n['seen'].get(key,0)+1
 if n['seen'][key]>=3:n.update(win=3,why='三次重复局面')
 elif n['quiet']>=60:
  a,c=b.count(1),b.count(2);n.update(win=3 if a==c else 1 if a>c else 2,why='60步无捕，按余子数')
 return n
def scenarios():
 rng=random.Random(630);samples=[];stats={};rep={};cap=0;arcmax=0
 for _ in range(32):
  s=start();path=[]
  for k in range(220):
   opts=moves(s);assert opts;i,j,c,_=rng.choice(opts);samples.append([s,i,j]);path.append([i,j]);s=play(s,i,j);cap+=bool(c);arcmax=max(arcmax,c)
   if s['win']:
    key=(s['win'],s['why']);stats[key]=stats.get(key,0)+1
    if key not in rep or len(path)<len(rep[key]):rep[key]=path
    break
 return samples,rep,stats,cap,arcmax
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='3009c6c2c2f35a2c823a339aaaff2779c9beff5ba839f7b3af0e2e774092ec8a';m=candidate(p,'const M=require("./core");console.log(JSON.stringify(Array.from({length:36},(_,i)=>Array.from({length:4},(_,d)=>M.step(i,d)))))')
 assert m==[[list(step(i,d)) if step(i,d) else None for d in range(4)] for i in range(36)]
 samples,replay,stats,cap,arcmax=scenarios();count=0
 for q in range(0,len(samples),150):
  ch=samples[q:q+150];out=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(ch)+'.map(([s,i,j])=>[M.moves(s),M.play(s,i,j)])))')
  for (s,i,j),(a,b) in zip(ch,out):assert sorted(a)==moves(s) and b==play(s,i,j);count+=1
 print('PASS all 144 track transitions,',count,'states explicit arc orbit and blockers; captures',cap,'max arcs',arcmax,'endings',stats)
 Path(__file__).with_name('P630-replays.json').write_text(json.dumps([dict(win=k[0],why=k[1],path=v) for k,v in replay.items()]))
