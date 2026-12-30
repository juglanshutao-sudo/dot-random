from pathlib import Path
import csv,sys,numpy as np, math
p=Path(sys.argv[1]);rows=list(csv.DictReader((p/'evidence/experiment.csv').open()))
assert len(rows)==40 and len({(r['degree'],r['span'],r['method']) for r in rows})==40
metrics={}; failures=[];conds={}
for r in rows:
 d=int(r['degree']);s=float(r['span']);m=int(r['M']);n=d+1
 x=np.array([1+s*(2*i/(m-1)-1) for i in range(m)])
 A=np.array([[v**j for j in range(n)] for v in x]);truth=np.array([(-1)**i/(i+1) for i in range(n)]);b=A@truth
 conds[d,s]=np.linalg.cond(A)
 assert m==d+6
 if r['ok']=='false':
  assert r['coefficients']==r['relative_coefficient_error']==r['relative_residual']==''
  assert float(r['tolerance'])>0 and r['reason'];failures.append((d,s,r['method']))
  continue
 assert r['ok']=='true';c=np.array([float(v) for v in r['coefficients'].split(';')]);assert len(c)==n and np.isfinite(c).all()
 e=np.linalg.norm(c-truth)/np.linalg.norm(truth);res=np.linalg.norm(A@c-b)/np.linalg.norm(b)
 assert abs(e-float(r['relative_coefficient_error']))<2e-14*(1+e),(r,e)
 # JS pow, sequential summation, BLAS arithmetic can differ at last ulp; scale for cancellation.
 bound=128*np.finfo(float).eps*max(1,np.linalg.norm(np.abs(A)@np.abs(c))/np.linalg.norm(b))
 assert abs(res-float(r['relative_residual']))<=bound,(r,res,bound)
 metrics[d,s,r['method']]=(e,res)
paired=[(k,metrics[k+('normal',)][0],metrics[k+('qr',)][0]) for k in conds if k+('normal',) in metrics and k+('qr',) in metrics]
assert len(paired)>0
print('rows',len(rows),'accepted',len(metrics),'rejected',len(failures),'paired',len(paired),'QR smaller coefficient error',sum(q<n for k,n,q in paired))
print('cond range',min(conds.values()),max(conds.values()),'successful QR errors', min(v[0] for k,v in metrics.items() if k[2]=='qr'),max(v[0] for k,v in metrics.items() if k[2]=='qr'))
print('degraded',failures)
