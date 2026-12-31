from pathlib import Path
import sys,hashlib,json,subprocess,random
import numpy as np
from scipy.optimize import brentq,root
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
r=random.Random(5059);cases=[{'b':b,'n':n,'x':x} for b in [-.8,-.55,-.01,0,1e-12,.73,2.6,3] for n in [4,7,18,64,128] for x in [r.random()]]
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases)]))
def check(q,d):
 b,n,x=q['b'],q['n'],q['x'];U=1+b/2
 def exact(x):
  if x==0 or x==1:return x
  return brentq(lambda t:t+b*t*t/2-U*x,0,1,xtol=1e-14)
 def flux(T):
  # physically equivalent two half-cell thermal resistance in series
  k=1+b*T
  return n*np.diff(T)/(0.5/k[:-1]+0.5/k[1:])
 def eq(v):
  f=flux(np.r_[0,v,1]);return np.diff(f)
 a=root(eq,np.linspace(0,1,n+1)[1:-1],tol=1e-11)
 T=np.r_[0,a.x,1];f=flux(T)
 assert np.max(abs(np.diff(f)))<1e-7
 assert np.max(abs(T-d['nodes']))<2e-10
 grid=np.linspace(0,1,n+1);ti=np.interp(x,grid,T);expect=[exact(x),ti,U,np.mean(f)]
 np.testing.assert_allclose(expect,d['values'],atol=2e-10,rtol=1e-9)
 np.testing.assert_allclose([exact(z) for z in np.linspace(0,1,81)],d['series'][0],atol=1e-11)
 np.testing.assert_allclose(np.interp(np.linspace(0,1,81),grid,T),d['series'][1],atol=1e-10)
 assert np.max(np.abs(flux(np.array(d['nodes']))-d['values'][3]))<1e-8
 return max(abs(np.array(d['nodes'])-[exact(z) for z in grid]))
for q,d in zip(cases,out):check(q,d)
print('40 independently solved nonlinear FV systems via scipy root; 3240 independent analytical brentq samples and interpolated points')
# verify refinement trend at every nonzero b
for b in [-.8,-.55,-.01,.73,2.6,3]:
 vals=[check(q,d) for q,d in zip(cases,out) if q['b']==b]
 assert all(a>z for a,z in zip(vals,vals[1:]))
print('six fresh nonconstant conductivity refinement trends passed')
import csv
ref=list(csv.DictReader(open(p/'evidence/reference.csv')));assert len(ref)==60
qc=[dict(b=float(z['beta']),n=int(z['N']),x=float(z['x'])) for z in ref]
rr=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(qc)]))
for q,d,z in zip(qc,rr,ref):
 e=check(q,d);assert abs(e-float(z['max_node_error']))<2e-10 and abs(d['values'][3]-float(z['root_flux']))<2e-10
print('60 archived reference rows independently re-solved')
