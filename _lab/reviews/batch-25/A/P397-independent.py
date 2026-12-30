import json,sys,gzip,hashlib,subprocess,math
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from collections import deque
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw)
def check(r):
 L=r.get('L',r.get('n'));R=r.get('R',r.get('n'));e=r['e'];edges=set(map(tuple,e))
 adj=[[]for _ in range(L)]
 for a,b in e:adj[a].append(b)
 A=csr_matrix((np.ones(len(e)),([a for a,b in e],[b for a,b in e])),shape=(L,R));truth=np.count_nonzero(maximum_bipartite_matching(A,perm_type='column')>=0)
 for k in ['dfs','hk']:
  z=r[k];m=z['match'];cover=z['cover'];assert len(m)==L and sum(v>=0 for v in m)==z['size']==truth and len(set(v for v in m if v>=0))==truth
  assert all((i,v)in edges for i,v in enumerate(m)if v>=0)
  assert len(cover['L'])+len(cover['R'])==truth and all(a in cover['L'] or b in cover['R']for a,b in e)
 # actual deterministic DFS count replay, predecessor dictionary rather than dual arrays
 mate={};scans=0
 def improve(a,seen):
  nonlocal scans
  for b in adj[a]:
   scans+=1
   if b in seen:continue
   seen.add(b)
   if b not in mate or improve(mate[b],seen):mate[b]=a;return True
  return False
 for i in range(L):improve(i,set())
 z=r['dfs'];assert scans==z['scans'] and z['attempts']==L and {b:a for a,b in enumerate(z['match'])if b>=0}==mate
 # independent layered augmenting replay using dict matches, BFS frontier queue, shortest terminal depth.
 lm={};rm={};bsc=dsc=0;ph=[]
 while True:
  D={i:0 for i in range(L)if i not in lm};q=deque(D);cut=math.inf
  while q:
   a=q.popleft()
   if D[a]>=cut:continue
   for b in adj[a]:
    bsc+=1
    if b not in rm:cut=min(cut,D[a]+1)
    elif rm[b]not in D:D[rm[b]]=D[a]+1;q.append(rm[b])
  if not math.isfinite(cut):break
  def step(a):
   nonlocal dsc
   for b in adj[a]:
    dsc+=1
    if (b not in rm and D[a]+1==cut)or(b in rm and D.get(rm[b],math.inf)==D[a]+1 and step(rm[b])):
     lm[a]=b;rm[b]=a;return True
   D[a]=math.inf;return False
  added=sum(step(a)for a in range(L)if a not in lm);ph.append(dict(cut=cut,added=added))
 z=r['hk'];assert ph==z['phases'] and bsc==z['bfsScans'] and dsc==z['dfsScans'] and lm=={a:b for a,b in enumerate(z['match'])if b>=0}
for r in rows:
 s=r['seed'];e=[]
 for a in range(r['n']):
  for b in range(r['n']):
   s=(1664525*s+1013904223)%2**32
   if s/2**32<r['p']:e.append([a,b])
 assert e==r['e'];check(r)
assert len(rows)==120
cases=[dict(L=L,R=R,e=e)for L,R,e in [(1,1,[]),(1,1,[[0,0]]),(1,80,[[0,j]for j in range(80)]),(80,1,[[j,0]for j in range(80)]),(80,80,[[i,j]for i in range(80)for j in range(80)]),(3,3,[[0,1],[0,0],[1,1],[2,2]])]]
(p/'a-inputs.json').write_text(json.dumps(cases))
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({...z,...M.solve(z.L,z.R,z.e)}))));"],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'edge graphs; independent SciPy maximum, all matching/cover/certificates & deterministic scans/phases PASS')
