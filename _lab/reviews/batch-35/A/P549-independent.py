from common import *
def connected(m):
 if not m:return False
 s=m&-m
 while True:
  q=(s|((s&0xeeee)>>1)|((s&0x7777)<<1)|(s>>4)|(s<<4))&m
  if q==s:return q==m
  s=q
def prepare(l):
 g=l['g'];reg=[sum(1<<i for i,j in enumerate(g) if j==r) for r in range(len(l['c']))];edges=[]
 for i in range(16):
  for j in range(i+1,16):
   if abs(i%4-j%4)+abs(i//4-j//4)==1 and g[i]!=g[j]:edges.append((i,j))
 return reg,edges
def valid(l,m,prep=None):
 reg,edges=prep or prepare(l);parts=[m&r for r in reg];nums=[s.bit_count() for s in parts]
 if any(n==0 or c and n!=c for n,c in zip(nums,l['c'])):return False
 if any(nums[l['g'][i]]==nums[l['g'][j]] or bool(m>>i&1 and m>>j&1) for i,j in edges):return False
 return all(connected(s) for s in parts)
def solve(l):
 pr=prepare(l);return [[(m>>i)&1 for i in range(16)] for m in range(1<<16) if valid(l,m,pr)]
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='61da7c600ded2211840ce30afbd1554727e867eca45b81b49dd56f5059c51633'
 levs=json.loads((p/'levels.json').read_text());assert len(levs)==4;cases=[];rng=random.Random(549)
 for l in levs:
  assert solve(l)==[l['solution']]
  pr=prepare(l);assert all(connected(r) for r in pr[0])
  m0=sum(v<<i for i,v in enumerate(l['solution']))
  for i in range(16):cases.append([l,m0^(1<<i)])
  for _ in range(500):cases.append([l,rng.randrange(1<<16)])
 got=candidate(p,'const M=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(([l,m])=>M.valid(l,Array.from({length:16},(_,i)=>m>>i&1)))))')
 assert got==[valid(l,m) for l,m in cases]
 print('PASS 4×65536 exhaustive bitboard flood-fill unique, region connected,',len(cases),'JS validator challenges')
