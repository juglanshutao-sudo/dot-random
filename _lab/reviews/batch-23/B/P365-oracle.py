from pathlib import Path
import hashlib,gzip,json,numpy as np
from scipy.sparse import csr_matrix
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().split()[0]
R=json.loads(raw);assert len(R)==192
slots=ops=0
for r in R:
 n=r['n'];s=r['seed'];p=r['p'];t=r['type']
 def rand():
  global s
  s=(1664525*s+1013904223)%2**32
  return s/2**32
 A=[]
 for i in range(n):
  row=[]
  for j in range(n):
   p2=p if t=='uniform' else (p if abs((i+.5)/n-(j+.5)/n)<.22 else p*.1) if t=='band' else (p if (i<n/2)==(j<n/2) else p*.15)
   row.append((-1 if rand()<.5 else 1)*(1+int(rand()*9)) if rand()<p2 else 0)
  A.append(row)
 x=[int(rand()*19)-9 for j in range(n)]
 assert A==r['A'] and x==r['x']
 A=np.array(A,dtype=np.int64);x=np.array(x);a=csr_matrix(A);y=A@x
 assert y.tolist()==r['dense']==r['sparse']==(a@x).tolist()
 assert a.data.tolist()==r['csr']['data'] and a.indices.tolist()==r['csr']['col'] and a.indptr.tolist()==r['csr']['ptr']
 assert r['denseCount']==dict(mul=n*n,add=n*n) and r['sparseCount']==dict(mul=a.nnz,add=a.nnz)
 assert r['denseSlots']==n*n and r['csrSlots']==2*a.nnz+n+1
 slots+=n*n;ops+=a.nnz
print('PASS all 192 regenerated matrices with NumPy dense and SciPy CSR exact; total dense slots',slots,'nnz',ops)
