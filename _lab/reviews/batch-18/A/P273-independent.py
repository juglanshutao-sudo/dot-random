import sys,json,subprocess,csv,math,itertools
from pathlib import Path
import numpy as np
import mpmath as mp
p=Path(sys.argv[1]);mp.mp.dps=80
def gen(n,kind,eps,seed):
 def r():
  nonlocal seed;seed=(1664525*seed+1013904223)%2**32;return seed/2**32
 if kind=='hilbert':return np.array([[1/(i+j+1) for j in range(n)] for i in range(n)])
 A=np.eye(n)
 if kind=='tiny':
  A[:2,:2]=[[eps,1],[1,1]]
  for i in range(2,n):
   A[i,i]=2+i/10
   for j in range(i):A[i,j]=(r()-.5)*.3
 else:
  A=np.array([[2*r()-1+(n if i==j else 0) for j in range(n)] for i in range(n)])
  A[[0,-1]]=A[[-1,0]]
 return A
def verify(r):
 n,kind,eps,seed,method=[r[k] for k in ['n','kind','eps','seed','method']]
 A=gen(n,kind,eps,seed);truth=np.array([1 if i%2==0 else -.5 for i in range(n)]);B=np.array(r['b']);assert np.max(abs(A-r['A']))<1e-14 and np.max(abs(A@truth-B))<1e-14
 M=np.column_stack([A,B]);growth=max(abs(A.flatten()));init=growth;swaps=0;pivots=[];status='success'
 for k in range(n):
  j=k+int(np.argmax(abs(M[k:,k]))) if method=='partial' else k
  if j!=k:M[[k,j]]=M[[j,k]];swaps+=1
  v=M[k,k];pivots.append(dict(k=k,p=j,pivot=v))
  if v==0:status='zero-pivot';break
  if not np.isfinite(v):status='nonfinite';break
  l=M[k+1:,k]/v;M[k+1:,k+1:]=M[k+1:,k+1:]-l[:,None]*M[k,k+1:];M[k+1:,k]=0
  if not np.isfinite(M).all():status='nonfinite';break
  growth=max(growth,np.max(abs(M[:,:n])))
 assert r['status']==status and r['swaps']==swaps and len(pivots)==len(r['pivots'])
 assert abs(r['growth']-growth/init)<1e-12*max(1,r['growth'])
 for a,b in zip(pivots,r['pivots']):assert a['k']==b['k'] and a['p']==b['p'] and a['pivot']==b['pivot']
 if status=='success':
  # Independent back solve with explicit scalar subtraction to avoid summation association changes.
  x=np.zeros(n)
  for i in reversed(range(n)):
   z=M[i,-1]
   for j in range(i+1,n):z-=M[i,j]*x[j]
   x[i]=z/M[i,i]
  assert np.array_equal(x,np.array(r['x']))
  # Independently evaluate exact rounded system at reported solution, and 80-digit direct solution where nonsingular.
  ma=mp.matrix(A.tolist());mb=mp.matrix(B.tolist());mx=mp.matrix(x.tolist())
  resid=max(abs(y) for y in ma*mx-mb)/max(abs(y) for y in mb)
  assert abs(float(resid)-r['residual'])<1e-12*max(1,abs(r['residual']))
  assert abs(np.max(abs(x-truth))-r['error'])<1e-12*max(1,r['error'])
  try:w=mp.lu_solve(ma,mb)
  except (ZeroDivisionError,ValueError):w=None
  if w is not None:
   assert max(abs(y) for y in ma*w-mb)<mp.mpf('1e-60')*max(1,max(abs(y) for y in mb))
 else:assert r['x'] is None and r['residual'] is None and r['error'] is None
 return r['error'] or 0
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==136
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==len(archive)
cases=[[n,k,e,s,m] for n in [2,14] for k in ['tiny','hilbert','random'] for e in ([0,1,1e-30,0.9999999999999999] if k=='tiny' else [0]) for s in [0,4294967295] for m in ['none','partial']]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for r in archive+out:verify(r)
for r,c in zip(archive,rows):
 assert c['status']==r['status'] and int(c['swaps'])==r['swaps']
 for k in ['growth','residual','error']:
  assert c[k]=='' if r[k] is None else float(c[k])==float(r[k])
print('136 archived +',len(cases),'boundaries; exact LCG, vectorized elimination/pivot replay and 80-digit rounded-system residual and oracle; CSV exact')
