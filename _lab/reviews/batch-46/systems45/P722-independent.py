from pathlib import Path
import numpy as np, json, subprocess, pathlib, math, hashlib
from scipy.integrate import quad
d=(Path(__file__).resolve().parents[4]/'p722-winkler-infinite-beam')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='5d39defb6f2f6d2f5c780526e68e609ab69527d475f49e044e2e59e04442ae17'
rng=np.random.default_rng(722)
cases=[dict(ei=float(e),k=float(k),force=float(f),x=float(x)) for e,k,f,x in zip(*[rng.uniform(10,1000,100),rng.uniform(1,1000,100),rng.uniform(1,100,100),rng.uniform(-20,20,100)])]
cases += [dict(ei=100,k=400,force=8,x=v) for v in [0,1,-1,5,-5,20]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model'); console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
mx=0
for c,r in zip(cases,out):
 ei,k,f,x=(c[key] for key in ['ei','k','force','x']);x=abs(x)
 # Fourier-domain ODE inverse transform, independent of closed form.
 def I(exp):
  fun=lambda q:q**exp/(ei*q**4+k)
  if x:return quad(fun,0,np.inf,weight='cos',wvar=x,epsabs=1e-12,limit=300,limlst=300)[0]
  return quad(fun,0,np.inf,epsabs=1e-12,limit=300)[0]
 w=f/math.pi*I(0)*1000
 m=ei*f/math.pi*I(2)
 np.testing.assert_allclose(r['values'][:2],[w,m],atol=2e-7,rtol=1e-7)
 assert abs(r['rows'][1][1]-f)<2e-6
 mx=max(mx,abs(w-r['values'][0]),abs(m-r['values'][1]))
print('106 independent Fourier inversion, displacement/moment max numeric error',mx,'total reaction conservation passed')
