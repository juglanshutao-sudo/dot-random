import json, itertools, random, subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==144
def oracle(n,edges):
 # Independent Boruvka rounds, each component selects cheapest outgoing edge.
 components=[{i} for i in range(n)]
 weight=0
 while len(components)>1:
  owner={i:j for j,c in enumerate(components) for i in c}
  cheapest={}
  for a,b,w in edges:
   x,y=owner[a],owner[b]
   if x==y: continue
   for c in (x,y):
    if c not in cheapest or (w,a,b)<cheapest[c]: cheapest[c]=(w,a,b)
  assert len(cheapest)==len(components)
  for w,a,b in sorted(set(cheapest.values())):
   ca=next(c for c in components if a in c)
   cb=next(c for c in components if b in c)
   if ca is cb:continue
   components.remove(ca);components.remove(cb);components.append(ca|cb);weight+=w
 return weight
def check(n,edges,w):
 assert len(edges)==n-1
 adj=[[] for _ in range(n)]
 for a,b,c in edges:
  adj[a].append(b);adj[b].append(a)
 seen={0};Q=[0]
 for a in Q:
  for b in adj[a]:
   if b not in seen:seen.add(b);Q.append(b)
 assert len(seen)==n and sum(e[2] for e in edges)==w
for r in rows:
 n,e,w=r['n'],r['input'],r['weight']
 assert w==oracle(n,e),r
 for alg in ['kruskal','prim']:
  t=r[alg]['edges'];assert all(x in e for x in t)
  check(n,t,w)
print(len(rows),'experiments matched independent Boruvka MST; both selected trees verified')
