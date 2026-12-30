from pathlib import Path
import sys,json,csv,subprocess,gzip
import numpy as np
p=Path(sys.argv[1]).resolve()
def verify(r):
 gap,kind,coeff,method,cap,tol=[r[k] for k in ['gap','kind','coeff','method','cap','tol']]
 Q=np.eye(3);v=np.array([1,2,3]);lam=np.array([1.,1-gap,.1])
 if kind=='rotated':Q-=2*np.outer(v,v)/(v@v)
 A=(Q*lam)@Q.T
 assert np.max(abs(A-np.array(r['A'])))<1e-15 and np.max(abs(Q-r['Q']))<1e-15
 assert np.max(abs(np.linalg.eigvalsh(A)-sorted(lam)))<1e-15
 x0=Q@coeff;x0/=np.linalg.norm(x0)
 ts=r['trace'];assert np.linalg.norm(ts[0]['x']-x0)<1e-14
 maxeq=0.;maxr=0.
 for i,t in enumerate(ts):
  x=np.array(t['x']);ax=A@x;rho=x@ax;res=np.linalg.norm(ax-rho*x)
  assert t['k']==i and abs(np.linalg.norm(x)-1)<1e-14 and abs(t['rho']-rho)<1e-14 and abs(res-t['residual'])<1e-14 and np.max(abs(Q.T@x-t['components']))<1e-14
  maxr=max(maxr,abs(res-t['residual']))
  if i==len(ts)-1:break
  y=np.array(ts[i+1]['x'])
  if method=='power':eq=np.linalg.norm(y-ax/np.linalg.norm(ax))
  else:
   B=A-np.eye(3)*t['rho'];z=B@y
   # backward error: shift-solve normalized update satisfies B*y parallel to x.
   eq=np.linalg.norm(z-x*(x@z))
   # compare to numpy solve only if shift system is sufficiently well-conditioned
   if np.linalg.cond(B)<1e8:
    u=np.linalg.solve(B,x);u/=np.linalg.norm(u);assert np.linalg.norm(u-y)<1e-7
  maxeq=max(maxeq,eq);assert eq<1e-12
  assert t['residual']>tol
 last=ts[-1];assert r['last']==last
 if r['status']=='converged':assert last['residual']<=tol
 elif r['status']=='cap':assert last['k']==cap and last['residual']>tol
 elif r['status']=='singular':
  B=A-np.eye(3)*last['rho'];assert np.linalg.svd(B,compute_uv=False)[-1]<1e-14 and last['residual']>tol
 else:raise AssertionError(r['status'])
 near=min(lam,key=lambda v:abs(v-last['rho']));assert near==r['nearest'] and abs(abs(near-last['rho'])-r['lambdaError'])<1e-15
 return maxeq,maxr
arch=p/'evidence/experiment.json';archive=json.loads(arch.read_text() if arch.exists() else gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()));assert len(archive)==64
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==64
cases=[[gap,kind,c,m,cap,tol] for gap in [.001,.8] for kind in ['diagonal','rotated'] for c in [[0,0,1],[0,1,0],[-1,1,.5],[1e-12,1,.2]] for m in ['power','rqi'] for cap,tol in [(1,1e-14),(40,1e-14)]]
js="const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
eq=res=0.;points=0
for r in archive+out:
 a,b=verify(r);eq=max(eq,a);res=max(res,b);points+=len(r['trace'])
for row,r in zip(rows,archive):
 assert row['status']==r['status'] and int(row['steps'])==r['last']['k']
 for k in ['rho','residual']:assert float(row[k])==r['last'][k]
 assert float(row['nearest'])==r['nearest'] and float(row['lambda_error'])==r['lambdaError']
print('64 archived +',len(cases),'extra,',points,'trace steps; eigvalsh, Rayleigh/residual, normalized backward update; max update error',eq,'residual discrepancy',res)
