from common import *
import itertools
def valid(g,a):
 if len(a)!=16:return False
 for i,r in enumerate(g):
  if a[i] not in (0,1,2) or (r==-1 and a[i]):return False
 for r in set(g)-{-1}:
  s=[a[i] for i in range(16) if g[i]==r]
  if s.count(1)!=1 or s.count(2)!=1:return False
 for i,v in enumerate(a):
  if not v:continue
  step=-4 if v==1 else 4;j=i+step
  if 0<=j<16 and g[j]!=-1 and a[j]!=v:return False
 return True
def solve(g):
 sets=[[i for i,r in enumerate(g) if r==r0] for r0 in sorted(set(g)-{-1})]
 out=[];count=0
 for pairs in itertools.product(*(itertools.permutations(s,2) for s in sets)):
  count+=1;a=[0]*16
  for i,j in pairs:a[i]=1;a[j]=2
  if valid(g,a):out.append(a)
 return out,count
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='3132dc552046c9e1c280357ae9a81a8babe1ce3d592b9c8668d07ed835e7e6bc'
 levels=json.loads((p/'levels.json').read_text());assert len(levels)==4
 count=0
 for lev in levels:
  g=lev['g'];out,n=solve(g);assert out==[lev['solution']];count+=n
  for r in set(g)-{-1}:
   cells={i for i,v in enumerate(g) if v==r};visited={min(cells)}
   while True:
    new=visited|{j for i in visited for j in cells if abs(i%4-j%4)+abs(i//4-j//4)==1}
    if new==visited:break
    visited=new
   assert visited==cells
  assert candidate(p,'console.log(JSON.stringify(require("./core").solve('+json.dumps(g)+')))')==out
 rng=random.Random(533);tests=[]
 for lev in levels:
  g=lev['g'];a=lev['solution']
  for i in range(16):
   for v in range(3):
    b=a.copy();b[i]=v;tests.append([g,b])
  for _ in range(500):
   b=a.copy()
   for j in rng.sample(range(16),rng.randrange(1,10)):b[j]=rng.randrange(3)
   tests.append([g,b])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(tests)+'.map(([g,a])=>M.valid(g,a))))')
 assert got==[valid(*v) for v in tests]
 print('PASS 4 connected/unique rooms',count,'ordered-pair exhaustive assignments',len(tests),'validator adversarial checks')
