from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.optimize import minimize_scalar
d=(Path(__file__).resolve().parents[4]/'p835-two-pole-differentiator')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='ea3f3b8aa32d856fdf9d7e08699ccacc97c63063dd62ce4ac8fc3b481a971714'
rng=np.random.default_rng(835)
cases=[dict(lam=float(l),g=float(g),x=float(x)) for l,g,x in zip(*[10**rng.uniform(-1,1,300),10**rng.uniform(-1,1,300),10**rng.uniform(-2,2,300)])]
cases += [dict(lam=l,g=g,x=x) for l in [.1,10] for g in [.1,10] for x in [.01,1,100]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 l,g,x=c['lam'],c['g'],c['x']
 H=lambda x:-1j*g*x/((1+1j*x)*(1+1j*l*x))
 v=H(x);p=np.angle(v,deg=True);p=p-360 if p>0 else p
 np.testing.assert_allclose(r['values'],[abs(v),g*x,p,abs(v)/(g*x)],rtol=1e-10,atol=1e-10)
 opt=minimize_scalar(lambda t:-abs(H(np.exp(t))),bounds=(-6,6),method='bounded',options={'xatol':1e-12})
 np.testing.assert_allclose(r['rows'][0][1],np.exp(opt.x),rtol=3e-7,atol=1e-8)
 np.testing.assert_allclose(r['rows'][1][1],-opt.fun,rtol=1e-10,atol=1e-10)
print('312 independent complex pole product plus numerical log-frequency peak checks')
