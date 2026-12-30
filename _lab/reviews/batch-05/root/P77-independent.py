from pathlib import Path
import sys,json
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==144
checked=0
for r in rows:
 n=r['n'];e=r['input'];weights={tuple(sorted((u,v))):w for u,v,w in e}
 for name in ('kruskal','prim'):
  t=r[name]['edges'];assert len(t)==n-1;assert len({tuple(sorted((u,v))) for u,v,w in t})==len(t);assert all(weights[tuple(sorted((u,v)))]==w for u,v,w in t);assert sum(w for u,v,w in t)==r['weight'];adj=[[] for _ in range(n)]
  for u,v,w in t:adj[u].append(v);adj[v].append(u)
  def connected(start,blocked=None):
   seen={start};q=[start]
   for u in q:
    for v in adj[u]:
     if blocked is not None and {u,v}==set(blocked):continue
     if v not in seen:seen.add(v);q.append(v)
   return seen
  assert len(connected(0))==n
  # Removing a tree edge defines a cut; no original edge crossing it may be lighter.
  for u,v,w in t:
   left=connected(u,(u,v));assert v not in left;cross=[z for a,b,z in e if (a in left)!=(b in left)];assert min(cross)==w,(r,name,u,v,w);checked+=1
print('Independent cut optimality certificates:',len(rows),'graphs × two trees,',checked,'fundamental cuts all minimal; connected and recorded weight match')
