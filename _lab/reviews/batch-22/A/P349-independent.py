import sys,json,gzip,hashlib,subprocess
from pathlib import Path
from collections import deque
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw)
def check(r):
 w=r.get('w',r.get('n'));h=r.get('h',r.get('n'));n=w*h;g=r['g'];adj=[]
 for i in range(n):
  y,x=divmod(i,w)
  adj.append([v for v in [i-1 if x else -1,i+1 if x<w-1 else -1,i-w if y else -1,i+w if y<h-1 else -1] if v>=0 and not g[v]] if not g[i] else [])
 src=[];dst=[]
 for i,neigh in enumerate(adj):src.extend([i]*len(neigh));dst.extend(neigh)
 mat=csr_matrix((np.ones(len(src)),(src,dst)),shape=(n,n));d=shortest_path(mat,directed=False,indices=[0,n-1])
 target=None if not np.isfinite(d[0,-1]) else int(d[0,-1])
 for k in ['single','bi']:
  z=r[k];assert z['distance']==target
  if target is None:assert z['path']==[]
  else:
   assert len(z['path'])==target+1 and z['path'][0]==0 and z['path'][-1]==n-1
   assert all(b in adj[a] for a,b in zip(z['path'],z['path'][1:]))
 # single exact FIFO queue occupancy reference
 seen={0};q=deque([0]);peak=1;expanded=0
 while q:
  u=q.popleft()
  if u==n-1:break
  expanded+=1
  for v in adj[u]:
   if v not in seen:seen.add(v);q.append(v);peak=max(peak,len(q))
 assert r['single']['expanded']==expanded and r['single']['peak']==peak
 z=r['bi']
 if n==1:assert z['expanded']==0 and z['peak']==1 and not z['layers'];return
 # independent layer-set wavefronts and full shortest-distance vectors for intersections, ordered only to measure queue peak.
 seen=[{0},{n-1}];fronts=[[0],[n-1]];depth=[0,0];best=None;peak=2;expanded=0
 for l in z['layers']:
  side=l['side'];o=1-side
  assert fronts[0] and fronts[1] and (best is None or depth[0]+depth[1]<best)
  assert side==(0 if len(fronts[0])<=len(fronts[1]) else 1) and l['depth']==depth[side] and l['expanded']==len(fronts[side])
  new=[];old=fronts[side];expanded+=len(old)
  for i,u in enumerate(old):
   for v in adj[u]:
    if v not in seen[side]:
     seen[side].add(v);new.append(v)
     peak=max(peak,len(old)-i-1+len(new)+len(fronts[o]))
  meet=seen[side]&seen[o]
  best=min((int(d[0,v]+d[1,v]) for v in meet),default=None)
  assert l['next']==len(new) and l['best']==best
  fronts[side]=new;depth[side]+=1
 assert not fronts[0] or not fronts[1] or (best is not None and depth[0]+depth[1]>=best)
 assert expanded==z['expanded'] and peak==z['peak']
for r in rows:
 s=r['seed'];g=[]
 for _ in r['g']:
  s=(s*1664525+1013904223)%2**32;g.append(int(s/2**32<r['p']))
 g[0]=g[-1]=0;assert g==r['g'];check(r)
assert len(rows)==150
cases=[dict(w=w,h=h,g=g) for w,h,g in [(1,1,[0]),(1,70,[0]*70),(70,1,[0]*70),(70,70,[0]*4900),(70,70,[0]+[1]*4898+[0]),(3,3,[0,1,0,0,0,0,0,1,0])]]
(p/'a-inputs.json').write_text(json.dumps(cases))
extra=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({...z,...M.solve(z.g,z.w,z.h)}))));"],cwd=p))
for r in extra:check(r)
print(len(rows),'raw+',len(extra),'edges independent SciPy sparse shortest paths, actual path and full layer/counters, all PASS')
