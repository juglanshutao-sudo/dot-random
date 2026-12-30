from pathlib import Path
import hashlib,gzip,json,numpy as np
from scipy.ndimage import label, generate_binary_structure
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==160
points=0
for r in R:
 n=r['n'];s=r['seed'];m=r['mode'];g=[]
 for y,x in np.ndindex((n,n)):
  s=(s*1664525+1013904223)%2**32;u=s/2**32;t=r['type']
  g.append(int(u<.15 if t=='sparse' else u<.75 if t=='dense' else (x+y)%2==0 if t=='checker' else u<(.85 if np.sin(x*.5)*np.cos(y*.5)>.1 else .1)))
 assert g==r['g']; a=np.array(g).reshape(n,n);ref,c=label(a,generate_binary_structure(2,1 if m==4 else 2))
 for k in ['bfs','uf']:
  z=r[k];assert z['count']==c and z['labels']==ref.ravel().tolist()
  assert z['neighbors']==sum(g)*(m if k=='bfs' else m//2)
  assert z['scan']==n*n*(1 if k=='bfs' else 2)
 assert r['bfs']['pops']==sum(g)
 u=r['uf'];assert u['provisional']-u['merges']==c
 assert u['findCalls']==sum(g)+2*u['unionCalls']
 points+=n*n
print('PASS independent source PRNG and SciPy connected labels 160 cases',points,'grid cells, count/counters')
