from common import *
from fractions import Fraction as F
import heapq,math
def ref(n,a):
 # shortest weighted cover path through distinct union masks; Dijkstra independent from subset enumeration and item-index DP
 target=(1<<n)-1;q=[(0,0)];dist={0:0}
 while q:
  c,m=heapq.heappop(q)
  if c!=dist[m]:continue
  if m==target:return c
  for s in a:
   z=m|s['mask'];v=c+s['cost']
   if v<dist.get(z,math.inf):dist[z]=v;heapq.heappush(q,(v,z))
 return None
def grease(n,a):
 target=(1<<n)-1;cov=0;seq=[];steps=[];cost=0;checks=0
 while cov!=target:
  checks+=len(a);v=[(F(s['cost'],(s['mask']&~cov).bit_count()),j) for j,s in enumerate(a) if s['mask']&~cov]
  if not v:return seq,None,steps,checks,target&~cov
  _,j=min(v);added=a[j]['mask']&~cov;cov|=added;seq.append(j);cost+=a[j]['cost'];steps.append(dict(j=j,added=added,gain=added.bit_count(),cost=cost))
 return seq,cost,steps,checks,0
def check(n,a,r):
 opt=ref(n,a);seq,cost,steps,checks,missing=grease(n,a)
 assert (r['greedy'],r['greedyCost'],r['steps'],r['checks'],r['missing'])==(seq,cost,steps,checks,missing)
 assert opt==r['optCost'] and r['subsets']==1<<len(a)
 if opt is not None:
  c=0;mask=0;ids=r['opt'];assert len(set(ids))==len(ids)
  for j in ids:mask|=a[j]['mask'];c+=a[j]['cost']
  assert c==opt and mask==(1<<n)-1
 else:assert not r['opt']
 return opt
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='a4d1045c734f63378cd9ed613a6f1a8ac42fd26f4a0c5a52da8c907b64720790'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==73
 for d in raw:check(d['n'],d['a'],d)
 rng=random.Random(589);cases=[]
 for _ in range(80):
  n=rng.randrange(1,11);a=[dict(mask=rng.randrange(1,1<<n),cost=rng.randrange(1,1001)) for _ in range(rng.randrange(1,15))];cases.append([n,a])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(([n,a])=>({...M.solve(n,a),oracle:M.oracle(n,a)}))))')
 for (n,a),r in zip(cases,got):assert check(n,a,r)==r['oracle']
 print('PASS 73 archives +80 new,',sum(1 for r in got if r['optCost'] is None),'infeasible, Dijkstra and rational greedy traces/witnesses')
