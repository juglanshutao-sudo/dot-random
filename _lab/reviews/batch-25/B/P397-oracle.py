from pathlib import Path
import hashlib,gzip,json,numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==120
edges=0
for r in R:
 n=r['n'];s=r['seed'];e=[]
 for i in range(n):
  for j in range(n):
   s=(s*1664525+1013904223)%2**32
   if s/2**32<r['p']:e.append([i,j])
 assert e==r['e'];G=np.zeros((n,n),dtype=np.int8)
 for i,j in e:G[i,j]=1
 m=maximum_bipartite_matching(csr_matrix(G),perm_type='column');ref=int((m>=0).sum())
 for k in ['dfs','hk']:
  z=r[k];assert len(z['match'])==n and z['size']==ref
  pairs=[(i,j) for i,j in enumerate(z['match']) if j>=0];assert len(pairs)==ref==len(set(j for i,j in pairs))
  assert all(G[i,j] for i,j in pairs)
  a,b=map(set,[z['cover']['L'],z['cover']['R']]);assert len(a)+len(b)==ref and all(i in a or j in b for i,j in e)
 assert sum(t['added'] for t in r['hk']['phases'])==ref
 assert all(a['cut']<b['cut'] for a,b in zip(r['hk']['phases'],r['hk']['phases'][1:]))
 edges+=len(e)
print('PASS 120 exact independent SciPy bipartite max matching and all cover certificates',edges,'edges, phases')
