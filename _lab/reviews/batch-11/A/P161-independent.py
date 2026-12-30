import sys,json,subprocess,csv,itertools,math
from pathlib import Path
import numpy as np
from scipy.linalg import lstsq
import mpmath as mp
p=Path(sys.argv[1]);arc=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(arc)==40
mp.mp.dps=85
cases=[dict(degree=d,span=s) for d,s in itertools.product([3,5,8,10],[.8,.2,.05,.01,.001])]+[dict(degree=d,span=s) for d,s in itertools.product([2,4,6,9,10],[.001,.017,1.])]
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.run(x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
counts={k:0 for k in ['normal','qr']};worst=0
for i,(case,d) in enumerate(zip(cases,out)):
 degree,span=case['degree'],case['span'];N=degree+1;M=degree+6
 x=1+span*(2*np.arange(M)/(M-1)-1);A=np.vander(x,N,increasing=True);truth=np.array([(-1)**i/(i+1) for i in range(N)]);b=A@truth
 assert np.allclose(A,d['A'],rtol=2e-14,atol=2e-14) and np.allclose(b,d['b'],rtol=2e-14,atol=2e-14)
 A=np.asarray(d['A']);b=np.asarray(d['b']);sv=np.linalg.svd(A,compute_uv=False);cond=sv[0]/sv[-1]
 # Independent high precision QR solution to ROUNDed data; coefficient truth and LS are not identical for ill-conditioning.
 MA=mp.matrix([[mp.mpf(float(v)) for v in r] for r in A]);MB=mp.matrix([mp.mpf(float(v)) for v in b])
 hi,res=mp.qr_solve(MA,MB);hp=np.asarray([float(v) for v in hi])
 svsol,_,rank,_=lstsq(A,b,lapack_driver='gelsd')
 for mode in ['normal','qr']:
  q=d[mode]
  expecttol=16*np.finfo(float).eps*max(M,N)*(np.max(abs(A.T@A)) if mode=='normal' else np.linalg.norm(A))
  assert abs(q['tol']-expecttol)<1e-12*max(1,expecttol)
  if q['ok']:
   counts[mode]+=1;coef=np.asarray(q['x']);err=np.linalg.norm(coef-truth)/np.linalg.norm(truth);resid=np.linalg.norm(A@coef-b)/np.linalg.norm(b)
   assert abs(err-q['error'])<1e-12*max(1,err) and abs(resid-q['residual'])<1e-12*max(1,resid)
   # For well conditioned regimes compare independently to high precision with a condition-scaled rounding tolerance.
   bound=(cond**(2 if mode=='normal' else 1))*np.finfo(float).eps*300
   if bound<1e-3:
    delta=np.linalg.norm(coef-hp)/max(1,np.linalg.norm(hp));worst=max(worst,delta);assert delta<max(1e-12,bound),(case,mode,delta,bound)
   # Returned solution residual should be small; rank-deficient cases reported separately rather than pretending coefficients are correct.
   assert resid<1e-8,(case,mode,resid)
  else:
   assert q['reason'] and cond>1e5,(case,cond,q)
  if i<20:
   r=next(x for x in arc if int(x['degree'])==degree and float(x['span'])==span and x['method']==mode)
   assert (r['ok']=='true')==q['ok'] and float(r['tolerance'])==q['tol']
   if q['ok']:assert [float(x) for x in r['coefficients'].split(';')]==q['x'] and float(r['relative_coefficient_error'])==q['error'] and float(r['relative_residual'])==q['residual']
   else:assert r['reason']==q['reason']
 if i<20:print(degree,span,'cond',f'{cond:.3g}','normal/qr',[(d[k]['ok'],d[k].get('error')) for k in ['normal','qr']])
print('40 archived method cases +30 boundary cases; independent SVD condition, 85digit rounded-data QR reference, residual/coefficient metrics and archive verified; successful',counts,'well conditioned max relative difference',worst)
