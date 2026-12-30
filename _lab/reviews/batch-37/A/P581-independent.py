from common import *
import itertools
def ray(l,c,d):
 # independently collect cells in line with positive directional projection, sorted by lattice distance.
 origin=l['clues'][c];x,y=origin%4,origin//4;dx,dy=[(0,-1),(1,0),(0,1),(-1,0)][d]
 cells=[]
 for i in range(16):
  u,v=i%4-x,i//4-y
  if u*dy==v*dx and u*dx+v*dy>0:cells.append((abs(u)+abs(v),i))
 res=[]
 for _,i in sorted(cells):
  if i in l['clues']:break
  res.append(i)
 return res
def solve(l):
 options=[]
 for i,num in enumerate(l['counts']):
  rays=[ray(l,i,d) for d in range(4)];poss=[]
  for a in itertools.product(*(range(len(r)+1) for r in rays)):
   if sum(a)!=num:continue
   mask=sum(1<<j for r,n in zip(rays,a) for j in r[:n]);poss.append((a,mask))
  options.append(poss)
 target=(1<<16)-1-sum(1<<j for j in l['clues']);out=[];checks=0
 for q in itertools.product(*options):
  checks+=1;mask=0
  for a,m in q:
   if mask&m:break
   mask|=m
  else:
   if mask==target:out.append([list(a) for a,m in q])
 return out,checks
def state(l,a):
 own=[-1]*16;ok=True;count=0
 for i,c in enumerate(l['clues']):
  for d in range(4):
   n=a[i][d];r=ray(l,i,d)
   if not isinstance(n,int) or n<0 or n>len(r):ok=False;continue
   for j in r[:n]:
    if own[j]>=0:ok=False
    own[j]=i*4+d;count+=1
 return dict(own=own,ok=ok,count=count)
def valid(l,a):
 s=state(l,a);return s['ok'] and s['count']==16-len(l['clues']) and all(sum(q)==c for q,c in zip(a,l['counts']))
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='19fa3d9fdcfaecb461ed422fbd43e6d40487dce5fe1481c5fe91c74d48ea4a3d'
 levs=json.loads((p/'levels.json').read_text());assert len(levs)==4
 count=0;cases=[];rng=random.Random(581)
 for l in levs:
  sol,n=solve(l);assert sol==[l['solution']];count+=n
  assert candidate(p,'console.log(JSON.stringify(require("./core").solve('+json.dumps(l)+')))')==sol
  for k in range(400):
   a=[row.copy() for row in l['solution']]
   for _ in range(rng.randrange(1,4)):a[rng.randrange(len(a))][rng.randrange(4)]=rng.randrange(-1,5)
   cases.append([l,a])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,a])=>[M.state(l,a),M.valid(l,a)])))');assert got==[[state(l,a),valid(l,a)] for l,a in cases]
 print('PASS four exact-cover unique,',count,'full clue combinations,',len(cases),'state/valid mutations')
