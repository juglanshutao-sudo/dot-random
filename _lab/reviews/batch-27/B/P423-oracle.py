from pathlib import Path
import json,itertools,statistics,math
R=json.loads(Path('evidence/raw.json').read_text());assert len(R)==18
for r in R:
 s=r['seed'];e=[]
 for i in range(6):
  for j in range(6):
   p=.42 if r['kind']=='uniform' else .2 if r['kind']=='sparse' else .65 if i<2 or j>3 else .17
   s=(1664525*s+1013904223)%2**32
   if s/2**32<p:e.append((i,j))
 assert list(map(list,e))==r['edges']
 # Independent pair order matrix: cost of right vertex u before v by reversed left ordering.
 C=[[sum(a>b for a,i in e for b,j in e if i==u and j==v) for v in range(6)] for u in range(6)]
 def count(o):return sum(C[u][v] for u,v in itertools.combinations(o,2))
 scores={j:[a for a,i in e if i==j] for j in range(6)}
 for k,f in [('bary',statistics.mean),('median',statistics.median),('initial',None)]:
  o=list(range(6)) if f is None else sorted(range(6),key=lambda j:(f(scores[j]) if scores[j] else math.inf,j))
  assert r[k]==dict(order=o,count=count(o))
 best=min((count(o),o) for o in itertools.permutations(range(6)))
 assert r['optimal']==dict(order=list(best[1]),count=best[0])
print('PASS all 18 independent seeded bipartite graphs, 12960 exhaustive right-layer permutations and crossing cost matrices, exact median/barycenter')
