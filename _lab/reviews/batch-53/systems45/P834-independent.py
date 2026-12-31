from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.integrate import quad
d=(Path(__file__).resolve().parents[4]/'p834-open-thinwall-torsion')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='a1f511a7011df7ebb5c13dfa073b5790bbd13c5618d0757ff678a2ca7069fbdf'
rng=np.random.default_rng(834)
cases=[dict(h=float(h),t=float(t)) for h,t in zip(*[rng.uniform(.5,2,80),rng.uniform(.005,.025,80)])]
cases += [dict(h=h,t=t) for h in [.5,1,2] for t in [.005,.015,.025]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
maxerr=0
for c,r in zip(cases,out):
 h,t=c['h'],c['t'];walls=[1,h,1,h]
 # Independent rectangular Prandtl stress-function integration in x.
 # y integration of base profile and odd-sine corrections leaves a stable exponential profile.
 def rect(w):
  n=np.arange(1,160,2,dtype=float);a=np.pi*n/t
  def fy(x):
   rat=np.exp(a*(x-w/2))*(1+np.exp(-2*a*x))/(1+np.exp(-a*w))
   return t**3/6-np.sum(16*t**3*rat/(np.pi**4*n**4))
  return 4*quad(fy,0,w/2,epsabs=1e-15,epsrel=1e-10,limit=150)[0]
 exact=sum(rect(w) for w in walls)
 open_approx=sum(w*t**3/3 for w in walls)
 closed_approx=4*h*h/sum(w/t for w in walls)
 np.testing.assert_allclose(r['values'],[open_approx,closed_approx,closed_approx/open_approx,closed_approx/open_approx],rtol=1e-10,atol=1e-12)
 np.testing.assert_allclose(r['rows'][0][1],exact,rtol=2e-7,atol=1e-13)
 assert all(x<y for x,y in zip(r['series'][0],r['series'][0][1:])) and all(x<y for x,y in zip(r['series'][1],r['series'][1][1:]))
 maxerr=max(maxerr,abs(r['rows'][0][1]-exact)/exact)
print('89 independent Prandtl stress-function integrated strip cases; max rel diff',maxerr)
