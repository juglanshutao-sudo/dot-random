import sys,json,gzip,hashlib,subprocess,math
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];rows=json.loads(raw)
def source(r):
 m=n=r['n'];prob=r['p'];s=r['seed'];t=r['type']
 def u():
  nonlocal s
  s=(1664525*s+1013904223)%2**32;return s/2**32
 A=[]
 for i in range(m):
  row=[]
  for j in range(n):
   p=prob if t=='uniform' else (prob if abs((i+.5)/m-(j+.5)/n)<.22 else prob*.1) if t=='band' else (prob if (i<m/2)==(j<n/2) else prob*.15)
   row.append((-1 if u()<.5 else 1)*(1+int(u()*9)) if u()<p else 0)
  A.append(row)
 x=[int(u()*19)-9 for _ in range(n)]
 assert A==r['A'] and x==r['x']
def check(r):
 A=np.asarray(r['A'],dtype=np.int64);x=np.asarray(r['x'],dtype=np.int64);q=csr_matrix(A)
 assert r['csr']==dict(data=q.data.tolist(),col=q.indices.tolist(),ptr=q.indptr.tolist())
 assert (A@x).tolist()==r['dense']==r['sparse']==(q@x).tolist()
 assert r['denseCount']==dict(mul=A.size,add=A.size) and r['sparseCount']==dict(mul=q.nnz,add=q.nnz)
 assert r['denseSlots']==A.size and r['csrSlots']==2*q.nnz+A.shape[0]+1
for r in rows:source(r);check(r)
assert len(rows)==192
cases=[dict(A=A,x=x)for A,x in [([[0]],[0]),([[10000]],[-10000]),([[0]*64]*64,[10000]*64),([[10000]*64]*64,[10000]*64),([[1,0,2],[0,-3,0]],[4,5,6]),([[10000],[-10000]],[10000]),([[0]*64],[1]*64)]]
(p/'a-inputs.json').write_text(json.dumps(cases))
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(z=>({...z,...M.solve(z.A,z.x)}))) )"],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'extreme, independent SciPy CSR arrays and NumPy int64 products, all counters and slots PASS; matrix values',sum(len(r['A'])*len(r['x'])for r in rows))
