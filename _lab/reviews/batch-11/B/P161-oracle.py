import csv,math
from pathlib import Path
import numpy as np
from scipy.linalg import qr,solve_triangular,lu_factor,lu_solve,svdvals
from scipy.linalg import LinAlgWarning
import warnings
warnings.simplefilter("ignore",LinAlgWarning)
rows=list(csv.DictReader(Path('evidence/experiment.csv').open()));assert len(rows)==40
fail={}
max_metric=0;finite=0;max_qr_diff=0;max_qr_scaled=0
for r in rows:
 degree=int(r['degree']);N=degree+1;M=degree+6;span=float(r['span']);x=np.array([1+span*(2*i/(M-1)-1)for i in range(M)])
 beta=np.array([(-1)**i/(i+1)for i in range(N)])
 # Build powers with scalar Python similar to JS pow, independent BLAS matrix model.
 A=np.array([[float(t)**j for j in range(N)]for t in x]);b=A@beta
 if r['method']=='qr':
  Q,R=qr(A,mode='economic',pivoting=False)
  tol=16*np.finfo(float).eps*max(M,N)*np.linalg.norm(A,'fro')
  piv=np.abs(np.diag(R))
  fail_index=next((i for i,v in enumerate(piv)if v<=tol),None)
 else:
  G=A.T@A
  tol=16*np.finfo(float).eps*max(M,N)*np.max(abs(G))
  LU,p=lu_factor(G)
  piv=np.abs(np.diag(LU));fail_index=next((i for i,v in enumerate(piv)if v<=tol),None)
 assert abs(float(r['tolerance'])-tol)<2e-12*max(1,tol)
 expected=fail_index is None;actual=r['ok']=='true'
 # Numerically near threshold, compare heuristic classification rather than equating with mathematical rank.
 if expected!=actual:
  assert np.any((piv>tol/4)&(piv<tol*4)),(r,piv,tol)
 if actual:
  z=np.array([float(v)for v in r['coefficients'].split(';')]);assert len(z)==N and np.all(np.isfinite(z));finite+=1
  coef=np.linalg.norm(z-beta)/np.linalg.norm(beta);res=np.linalg.norm(A@z-b)/np.linalg.norm(b)
  for got,calc in [(float(r['relative_coefficient_error']),coef),(float(r['relative_residual']),res)]:
   d=abs(got-calc);max_metric=max(max_metric,d);assert d<1e-12*max(1,abs(calc)),(r,calc,d)
  if r['method']=='qr' and expected:
   q=solve_triangular(R,Q.T@b)
   cond=np.linalg.cond(A)
   delta=np.linalg.norm(q-z)/np.linalg.norm(beta);max_qr_diff=max(delta,max_qr_diff)
   # Roundoff amplification by condition number is expected with near singular Vandermonde.
   scale=np.finfo(float).eps*cond;assert delta<max(1e-10,100*scale),(r,cond,delta)
   max_qr_scaled=max(max_qr_scaled,delta/max(scale,1e-300))
  if r['method']=='normal' and expected:
   q=lu_solve((LU,p),A.T@b);delta=np.linalg.norm(q-z)/np.linalg.norm(beta);scale=np.finfo(float).eps*np.linalg.cond(G);assert delta<max(1e-10,100*scale),(r,delta,scale)
 else:
  fail[r['method']]=fail.get(r['method'],0)+1
  assert not r['coefficients'] and not r['relative_coefficient_error'] and not r['relative_residual']
print(len(rows),'all raw records, finite',finite,'heuristic failures',fail,'max metric absolute',max_metric,'QR coefficient difference',max_qr_diff,'condition-scaled ratio',max_qr_scaled)
