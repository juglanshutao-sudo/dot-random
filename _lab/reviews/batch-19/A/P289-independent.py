import json,sys,subprocess,csv,math
from pathlib import Path
import numpy as np
from scipy.fft import dst,idst
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
def calc(r):
 n=r['N']; ev=4*n*n*np.sin(np.pi*np.arange(1,n)/(2*n))**2
 x=np.ones(n-1) if r['initial']=='uniform' else np.arange(1,n,dtype=float)
 x/=np.linalg.norm(x)
 for j,t in enumerate(r['trace']):
  a=dst(x,type=1,norm='ortho')
  lam=float(np.sum(ev*a*a));res=float(np.linalg.norm((ev-lam)*a))
  # FFT vector transforms accumulate tiny high-frequency residual; scale absolute tolerance by N^2.
  assert abs(lam-t['lambda']) < 2e-12*n*n,(n,j,lam,t)
  assert abs(res-t['residual']) < 2e-14*n*n+1e-13,(n,j,res,t)
  assert t['k']==j
  if j+1<len(r['trace']): 
   assert t['residual']>r['tol']
   x=idst(a/ev,type=1,norm='ortho');x/=np.linalg.norm(x)
 assert np.max(np.abs(x-r['unitVector']))<1e-11
 assert np.max(np.abs(np.r_[0,x/max(abs(x)),0]-r['shape']))<1e-11
 assert abs(r['discrete']-ev[0])<1e-12 and abs(r['exact']-math.pi**2)<1e-14
 assert abs(r['error']-abs(r['lambda']-math.pi**2))<1e-14
 assert r['status']==('converged' if r['residual']<=r['tol'] else 'cap')
 assert r['steps']==len(r['trace'])-1 and (r['status']=='converged' or r['steps']==r['cap'])
cases=[(n,m,k,t) for n in [4,5,17,257,512] for m in ['uniform','ramp'] for k,t in [(1,1e-12),(200,1e-12),(30,1e-4)]]
extra=json.loads(subprocess.check_output(['node','-e',"const m=require('./model.js');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>m.run(...x))))",json.dumps(cases)],cwd=p))
for j,r in enumerate(rows+extra): calc(r)
assert len(rows)==16
c=list(csv.DictReader((p/'evidence/experiment.csv').open()))
for a,b in zip(c,rows):
 for k,v in a.items():
  assert v==b[k] if isinstance(b[k],str) else float(v)==b[k]
print('spectral DST recurrence',len(rows),'archived +',len(extra),'edge cases',sum(len(r['trace']) for r in rows+extra),'states; CSV all; status/finite shape; PASS')
