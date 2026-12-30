import json,gzip,hashlib
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==150
wins=loss=ties=0
for r in R:
 n=r['n'];s=r['seed'];A=[]
 for i in range(n*n):
  s=(1664525*s+1013904223)%2**32;A.append(int(s/2**32<r['p']))
 A[0]=A[-1]=0;assert A==r['g'];I=[];J=[]
 for y,x in np.ndindex((n,n)):
  u=y*n+x
  if A[u]:continue
  for dy,dx in [(0,1),(1,0)]:
   Y,X=y+dy,x+dx
   if Y<n and X<n and not A[Y*n+X]:I.append(u);J.append(Y*n+X)
 G=csr_matrix((np.ones(len(I)),(I,J)),shape=(n*n,n*n))
 dist=shortest_path(G,directed=False,indices=0,unweighted=True)[-1]
 for k in ['single','bi']:
  z=r[k];p=z['path']
  if np.isfinite(dist):
   assert z['distance']==dist and len(p)==dist+1 and p[0]==0 and p[-1]==n*n-1
   assert all(not A[v] for v in p) and all(abs(a%n-b%n)+abs(a//n-b//n)==1 for a,b in zip(p,p[1:]))
  else:assert z['distance'] is None and not p
  assert z['expanded']<=2*sum(not v for v in A)
 assert sum(v['expanded'] for v in r['bi']['layers'])==r['bi']['expanded']
 a,b=r['single']['expanded'],r['bi']['expanded'];wins+=b<a;loss+=b>a;ties+=b==a
print('PASS 150 exact seeded grids and SciPy sparse shortest-path truth, all paths, layer counts; expanded wins/loss/ties',wins,loss,ties)
