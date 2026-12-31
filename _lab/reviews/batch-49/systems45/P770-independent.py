from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.integrate import quad
d=(Path(__file__).resolve().parents[4]/'p770-finite-line-electric-limits')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='9cdb9ad0ba04eba1534dad648e89bcd0b8a3d228886b86610c4bf053865aa598'
rng=np.random.default_rng(770)
cases=[dict(rho=float(x)) for x in 10**rng.uniform(-1,2,300)]+[dict(rho=x) for x in [.1,1,100]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
maxerr=[0,0]
for c,r in zip(cases,out):
 rho=c['rho']
 # Integrate finite charge distribution, independently of asinh closed form.
 v=quad(lambda z:1/np.sqrt(rho*rho+z*z),-1,1,epsabs=1e-13,epsrel=1e-13)[0]
 e=quad(lambda z:rho/(rho*rho+z*z)**1.5,-1,1,epsabs=1e-13,epsrel=1e-13)[0]
 np.testing.assert_allclose(r['values'][:2],[v,e],atol=1e-12,rtol=1e-12)
 assert r['values'][2]>=e and r['values'][3]>=e
 maxerr[0]=max(maxerr[0],r['rows'][1][1]);maxerr[1]=max(maxerr[1],r['rows'][2][1])
 assert r['rows'][1][1]<1e-6 and r['rows'][2][1]<1e-6
assert out[-3]['series'][0][0]>.99 and out[-3]['series'][0][-1]<.011
assert out[-3]['series'][1][0]<.1 and out[-3]['series'][1][-1]>.999
print('303 adaptive line-charge quadrature cases; midpoint max absolute potential/field errors',maxerr)
