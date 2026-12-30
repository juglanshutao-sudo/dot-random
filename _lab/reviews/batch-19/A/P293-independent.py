import json,sys,subprocess
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);d=json.loads(subprocess.check_output(['node','-e',"const M=require('./core.js');console.log(JSON.stringify({edges:M.edges,levels:[0,1,2,3].map(i=>M.level(i)),solutions:[0,1,2,3].map(i=>M.solve(M.level(i))[0].edges),count:M.cycles.length}))"],cwd=p))
es=d['edges'];adj=[[] for _ in range(16)]
for k,(a,b) in enumerate(es):adj[a].append((b,k));adj[b].append((a,k))
# enumerate all 2^24 subsets, vertex degree 0/2 prune; single component and clue checking independently.
solutions=[[] for _ in d['levels']];loops=0
for start in range(0,1<<24,1<<17):
 a=np.arange(start,start+(1<<17),dtype=np.uint32)
 for ns in adj:
  degree=sum(((a>>k)&1) for _,k in ns)
  a=a[(degree==0)|(degree==2)]
 for mask in a.tolist():
  if mask==0:continue
  active={i:[j for j,k in ns if mask&(1<<k)] for i,ns in enumerate(adj)}
  active={i:ns for i,ns in active.items() if ns}
  st=[min(active)];seen=set(st)
  while st:
   for j in active[st.pop()]:
    if j not in seen:seen.add(j);st.append(j)
  if len(seen)!=len(active):continue
  loops+=1
  turns={i:abs(ns[0]-i)!=abs(ns[1]-i) for i,ns in active.items()}
  for l,sol in zip(d['levels'],solutions):
   ok=True
   for i,c in enumerate(l['clues']):
    if c==0:continue
    if i not in active:ok=False;break
    n=active[i]
    if c==1 and (not turns[i] or any(turns[j] for j in n)):ok=False;break
    if c==2 and (turns[i] or not any(turns[j] for j in n)):ok=False;break
   if ok:sol.append([k for k in range(24) if mask&(1<<k)])
assert loops==d['count']
assert all(len(s)==1 and s[0]==t for s,t in zip(solutions,d['solutions']))
print('2^24 edge subsets; independent degree/component',loops,'single loops; four unique',d['solutions'])
(p/'a-solutions.json').write_text(json.dumps(d['solutions']))
