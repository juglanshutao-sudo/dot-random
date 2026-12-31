from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
d=(Path(__file__).resolve().parents[4]/'p786-rigid-center-of-percussion')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='544d6d3c4d0eb09e93a49ca97f3c565b149a5e4c087c3d914648c5865b769807'
rng=np.random.default_rng(786)
cases=[dict(k=float(k),b=float(b)) for k,b in zip(*[rng.uniform(0,1.5,300),rng.uniform(0,4,300)])]
cases += [dict(k=k,b=b) for k in [0,.7,1.5] for b in [0,1+k*k,4]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 m=float(rng.uniform(.1,100));a=float(rng.uniform(.01,2));J=float(rng.uniform(1,10))*rng.choice([-1,1]);kg=c['k']*a;b=c['b']*a;I=m*(a*a+kg*kg)
 # Independently solve linear impulse momentum unknowns [delta omega, support impulse].
 dw,R=np.linalg.solve([[I,0],[m*a,-1]],[J*b,J])
 star=I/(m*a*a)
 np.testing.assert_allclose(r['values'],[star,R/J,m*a*dw/J,dw*m*a/J],rtol=1e-10,atol=1e-10)
 assert abs(r['rows'][0][1])<1e-12 and abs(r['rows'][1][1])<1e-12
print('309 independent dimensional 2x2 impulse-momentum solves and residual checks')
