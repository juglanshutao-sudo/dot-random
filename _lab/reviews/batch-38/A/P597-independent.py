from common import *
import itertools
def legal(l,a,i,v):
 g,c=l['g'],l['c'];r=g[i];n=g.count(r)
 if not isinstance(v,int) or v<1 or v>n or c[i] and c[i]!=v:return False
 for j,x in enumerate(a):
  if j==i or not x:continue
  same=g[j]==r;near=abs(i%4-j%4)+abs(i//4-j//4)==1
  if x==v and (same or near):return False
  if same and i%4==j%4 and abs(i//4-j//4)==1:
   if (i<j and v<=x) or (j<i and x<=v):return False
 return True
def valid(l,a):return len(a)==16 and all(legal(l,a,i,v) for i,v in enumerate(a))
def solve(l):
 g,c=l['g'],l['c'];regs=[[i for i,r in enumerate(g) if r==v] for v in sorted(set(g))];opts=[]
 for cells in regs:
  can=[]
  for v in itertools.permutations(range(1,len(cells)+1)):
   a=dict(zip(cells,v))
   if any(c[i] and a[i]!=c[i] for i in cells):continue
   if any(i+4 in a and a[i]<=a[i+4] for i in cells):continue
   can.append(a)
  opts.append(can)
 count=0;out=[]
 for q in itertools.product(*opts):
  count+=1;a=[0]*16
  for row in q:
   for i,v in row.items():a[i]=v
  if valid(l,a):out.append(a)
 return out,count
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='15f1dc03f583ab07ef16709cb7e0a9703b1c889bab46435d28ac1a1ee6ac14bb'
 levs=json.loads((p/'levels.json').read_text());assert len(levs)==4;n=0;cases=[];rng=random.Random(597)
 for l in levs:
  sols,count=solve(l);assert sols==[l['solution']];n+=count
  assert candidate(p,'console.log(JSON.stringify(require("./core").solve('+json.dumps(l)+')))')==sols
  for i in range(16):
   for v in range(6):
    a=l['solution'].copy();a[i]=v;cases.append([l,a,i,v])
  for _ in range(300):
   a=l['solution'].copy()
   for i in rng.sample(range(16),rng.randrange(1,7)):a[i]=rng.randrange(6)
   i=rng.randrange(16);v=rng.randrange(6);cases.append([l,a,i,v])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,a,i,v])=>[M.legal(l,a,i,v),M.valid(l,a)])))')
 assert got==[[legal(l,a,i,v),valid(l,a)] for l,a,i,v in cases]
 print('PASS all four unique',n,'per-region permutation combinations,',len(cases),'independent local/global checks')
