import sys,json,subprocess,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.layouts.map((x,i)=>{let p=m.generate(x,m.seeds[i]);return {p,s:m.solve(p)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for row in out:
 l=row['p'];pts=l['points'];edges=list(map(tuple,l['edges']));n=len(pts);target=np.array(l['target'])
 ref=set()
 for i,(x,y) in enumerate(pts):
  for dx,dy in [(1,0),(0,1)]:
   candidates=[(abs((u-x)+(v-y)),j) for j,(u,v) in enumerate(pts) if (u-x)*dx+(v-y)*dy>0 and (u-x)*dy==(v-y)*dx]
   if candidates:ref.add(tuple(sorted((i,min(candidates)[1]))))
 assert ref==set(edges)
 # Independent exhaustive assignment, vectorized incidence constraints.
 m=len(edges);ids=np.arange(3**m,dtype=np.int64);assign=np.column_stack([(ids//(3**j))%3 for j in range(m)])
 incidence=np.zeros((m,n),dtype=np.int64)
 for i,(a,b) in enumerate(edges):incidence[i,[a,b]]=1
 good=assign[np.all(assign@incidence==target,axis=1)]
 def check(a):
  active=[(pts[i],pts[j]) for (i,j),v in zip(edges,a) if v]
  def cross(v,w,u):return (w[0]-v[0])*(u[1]-v[1])-(w[1]-v[1])*(u[0]-v[0])
  for (s,t),(u,v) in itertools.combinations(active,2):
   if cross(s,t,u)*cross(s,t,v)<0 and cross(u,v,s)*cross(u,v,t)<0:return False
  seen={0}
  while True:
   nxt=seen|{j for (i,j),v in zip(edges,a) if v and i in seen}|{i for (i,j),v in zip(edges,a) if v and j in seen}
   if nxt==seen:break
   seen=nxt
  return len(seen)==n
 sol=[a.tolist() for a in good if check(a)]
 assert sol==row['s'] and len(sol)==1
 print(n,'islands',m,'edges',len(ids),'assignments',len(good),'degree-feasible; unique connected noncrossing')
