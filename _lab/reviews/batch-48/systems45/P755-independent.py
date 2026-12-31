from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.optimize import brentq
d=(Path(__file__).resolve().parents[4]/'p755-parallel-rlc-admittance')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='f695be1bb86a57adb2afe0bdd785be80658d0ee8237009c82d4e2b822493c6cd'
rng=np.random.default_rng(755)
cases=[dict(r=float(r),l=float(l),c=float(c),x=float(x)) for r,l,c,x in zip(*[rng.uniform(10,1000,300),rng.uniform(1,100,300),rng.uniform(1,100,300),10**rng.uniform(-1,1,300)])]
cases += [dict(r=r,l=l,c=c,x=x) for r in [10,1000] for l in [1,100] for c in [1,100] for x in [.1,1,10]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 R=c['r'];L=c['l']*.001;C=c['c']*1e-6;x=c['x'];w0=1/math.sqrt(L*C);f0=w0/(2*np.pi)
 def z(w):return 1/(1/R+1/(1j*w*L)+1j*w*C)
 Z=z(w0*x);q=R*np.sqrt(C/L);np.testing.assert_allclose(r['values'],[f0,abs(Z),np.angle(Z,deg=True),q],rtol=1e-10,atol=1e-9)
 obj=lambda a:abs(z(a*w0))/R-1/np.sqrt(2)
 lo=brentq(obj,1e-8,1,xtol=1e-14)*f0;hi=brentq(obj,1,1e8,xtol=1e-14)*f0
 np.testing.assert_allclose([r['rows'][i][1] for i in range(3)],[lo,hi,hi-lo],rtol=1e-8,atol=1e-8)
print('324 independent complex branch impedances and numerical half-power roots match')
