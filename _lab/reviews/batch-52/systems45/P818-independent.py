from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.integrate import quad
d=(Path(__file__).resolve().parents[4]/'p818-curved-beam-neutral-axis')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='01eea5249e7572836b87f8de7107bf7920b069ad396ca2247d7c9d1548afabc7'
rng=np.random.default_rng(818)
cases=[dict(ri=float(r),z=float(z)) for r,z in zip(*[rng.uniform(.2,20,300),rng.uniform(0,1,300)])]
cases += [dict(ri=r,z=z) for r in [.2,1,20] for z in [0,.5,1]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
maxerr=0
for c,r in zip(cases,out):
 ri,z=c['ri'],c['z']
 # Curved theory stress is A/r+B. Determine both constants from independent numerical equilibrium integrals.
 q=lambda f:quad(f,0,1,epsabs=1e-13,epsrel=1e-13)[0]
 A,B=np.linalg.solve([[q(lambda z:1/(ri+z)),1],[q(lambda z:(.5-z)/(ri+z)),0]],[0,1])
 stress=A/(ri+z)+B; neutral=-A/B-ri; ecc=.5-neutral
 np.testing.assert_allclose(r['values'],[stress,6-12*z,neutral,ecc],rtol=1e-9,atol=1e-9)
 assert abs(r['rows'][2][1])<2e-6 and abs(r['rows'][3][1]-1)<2e-6
 maxerr=max(maxerr,abs(r['rows'][2][1]),abs(r['rows'][3][1]-1))
print('309 independent quadrature equilibrium systems; normalized force/moment residual max',maxerr)
