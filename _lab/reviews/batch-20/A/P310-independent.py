import json,sys,subprocess
from pathlib import Path
from functools import lru_cache
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify([0,1,2,3].map(i=>M.level(i))))"],cwd=p))
# precompute directional rays via intersecting lattice coordinates.
rays=[]
for i in range(16):
 y,x=divmod(i,4);rays.append([tuple((y+dy*j)*4+x+dx*j for j in range(1,4) if 0<=y+dy*j<4 and 0<=x+dx*j<4) for dy in [-1,0,1] for dx in [-1,0,1] if dy or dx])
def flips(mine,other,i):
 out=0
 for ray in rays[i]:
  r=0
  for j in ray:
   if other>>j&1:r|=1<<j
   elif mine>>j&1:out|=r;break
   else:break
 return out
@lru_cache(None)
def children(black,white,t):
 mine,other=(black,white) if t==1 else (white,black);free=~(mine|other)&65535
 out=[]
 for i in range(16):
  if free>>i&1:
   f=flips(mine,other,i)
   if f:
    a=mine|f|1<<i;b=other&~f;out.append((i,a,b) if t==1 else (i,b,a))
 return tuple(out)
records={}
@lru_cache(None)
def score(b,w,t):
 ch=children(b,w,t)
 if ch:vals=[score(a,z,-t) for _,a,z in ch];v=(max if t==1 else min)(vals);best=next(i for (i,a,z),k in zip(ch,vals) if k==v)
 else:v=score(b,w,-t) if children(b,w,-t) else b.bit_count()-w.bit_count();best=None
 records[(b,w,t)]=(v,best,[i for i,_,_ in ch]);return v
for l in d:
 b=sum(1<<i for i,x in enumerate(l['b']) if x==1);w=sum(1<<i for i,x in enumerate(l['b']) if x==-1);score(b,w,l['t'])
inputs=[(b,w,t) for b,w,t in records]
(p/'a-states.json').write_text(json.dumps(inputs))
author=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');let p=require('./a-states.json');console.log(JSON.stringify(p.map(([a,b,t])=>{let z=Array.from({length:16},(_,i)=>(a>>i)&1?1:(b>>i)&1?-1:0);return [M.score(z,t),M.hint(z,t),M.moves(z,t)]})));"],cwd=p))
for a,r in zip(inputs,author):assert r==list(records[tuple(a)])
paths=[]
for l in d:
 b=sum(1<<i for i,x in enumerate(l['b']) if x==1);w=sum(1<<i for i,x in enumerate(l['b']) if x==-1);t=l['t'];path=[]
 while children(b,w,t):
  val,move,legal=records[b,w,t];ch=next(v for v in children(b,w,t) if v[0]==move);b,w=ch[1:];t=-t;passed=False
  if not children(b,w,t) and children(b,w,-t):t=-t;passed=True
  path.append(dict(move=move,legal=legal,value=val,black=b,white=w,passed=passed))
 paths.append(path)
(p/'a-paths.json').write_text(json.dumps(paths))
print(len(records),'all reachable states bitboard exact score/hint/moves; chosen game lengths',[len(x) for x in paths],'PASS')
