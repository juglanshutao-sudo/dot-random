from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.integrate import quad
d=(Path(__file__).resolve().parents[4]/'p738-spherical-capacitor-energy')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='d7e9e29b19bb871cf90fdf3f10173d2eddd4a2f069c1c3d1230c124e9a806512'
rng=np.random.default_rng(738)
cases=[dict(a=float(a),ratio=float(b),er=float(c),q=float(q),rfrac=float(r)) for a,b,c,q,r in zip(*[rng.uniform(1,10,300),rng.uniform(1.1,10,300),rng.uniform(1,10,300),rng.uniform(-10,10,300),rng.uniform(0,1,300)])]
cases += [dict(a=1,ratio=10,er=1,q=q,rfrac=r) for q in [-10,0,10] for r in [0,1]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
maxerr=0
for c,res in zip(cases,out):
 a=c['a']*.01;b=a*c['ratio'];eps=8.8541878128e-12*c['er'];q=c['q']*1e-9;r=a+(b-a)*c['rfrac']
 # Integrate field from boundary outward using flux conservation, independent of closed-form capacitor expression.
 unit=lambda z:1/(4*np.pi*z*z*eps)
 u=quad(unit,a,b,epsabs=1e-4,epsrel=1e-12)[0]
 voltage=quad(lambda z:q*unit(z),r,b,epsabs=1e-12,epsrel=1e-12)[0]
 energy=quad(lambda z:.5*eps*(q*unit(z))**2*4*np.pi*z*z,a,b,epsabs=1e-16,epsrel=1e-12)[0]
 expect=[1/u*1e12,q*u,q*unit(r),energy*1e9]
 np.testing.assert_allclose(res['values'],expect,rtol=1e-10,atol=1e-9);np.testing.assert_allclose(res['rows'][0][1],voltage,rtol=1e-10,atol=1e-9)
 if energy:
  rel=abs(res['rows'][1][1]-energy*1e9)/(energy*1e9);maxerr=max(maxerr,rel);assert rel<.001
 else:assert res['rows'][1][1]==0
print('306 independent adaptive quadratures, all analytic metrics and voltage agree; midpoint maximum relative error',maxerr)
