import json,functools,math
from pathlib import Path
from itertools import product
@functools.lru_cache(None)
def depths(n):
 if n==0:return [()]
 return [tuple(x+1 for x in L)+(1,)+tuple(x+1 for x in R) for k in range(n) for L in depths(k) for R in depths(n-k-1)]
def audit(r):
 w=r['w'];n=len(w);best=min(sum(x*y for x,y in zip(w,d)) for d in depths(n))
 assert r['oracle']==best==r['optimal']['cost']
 assert r['enumerated']==len(depths(n))==math.comb(2*n,n)//(n+1)
 def walk(t,low,high,depth=1):
  if t is None:
   assert low>high
   return 0
  k=t['key'];assert low<=k<=high
  return w[k-1]*depth+walk(t['left'],low,k-1,depth+1)+walk(t['right'],k+1,high,depth+1)
 for key in ['optimal','median']:
  assert walk(r[key]['tree'],1,n)==r[key]['cost']
  for rec in r[key]['paths']:
   assert rec['weighted']==rec['frequency']*len(rec['path']) and rec['key']==rec['path'][-1]
 for l in range(n):
  for h in range(l,n):
   assert r['D'][l][h]==min(sum(x*y for x,y in zip(w[l:h+1],d)) for d in depths(h-l+1))
 assert r['median']['cost']>=best
rows=json.loads(Path('evidence/experiment.json').read_text())
for r in rows:audit(r)
print('PASS archived',len(rows),'explicit weighted-depth vectors over Catalan shapes, every DP interval and both tree traversals')
