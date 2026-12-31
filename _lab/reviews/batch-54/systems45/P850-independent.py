from pathlib import Path
import json,subprocess,hashlib,sys,random,numpy as np
d=next(Path(__file__).resolve().parents[4].glob('p850-*'))
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[1]
rng=random.Random(850)
cases=[dict(p=p,x=x,w=w) for p in [.1,2,5] for x in [0,1,2] for w in [0,1,3]]+[dict(p=rng.uniform(.1,5),x=rng.uniform(0,2),w=rng.uniform(0,3)) for _ in range(300)]
script="const {solve}=require(process.argv[1]);const fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(solve)))"
out=json.loads(subprocess.check_output(['node','-e',script,str(d/'model.js')],input=json.dumps(cases).encode()))
# Solve four equations (global vertical, global moment about A, right segment vertical, right segment moment about H)
mat=np.array([[1,1,1,0],[0,2,5,0],[0,0,1,1],[0,0,2,0]],float)
maxerr=0.
for c,z in zip(cases,out):
 p,x,w=c['p'],c['x'],c['w']
 expected=np.linalg.solve(mat,[3*w+p,4.5*w+(3+x)*p,p,p*x])
 maxerr=max(maxerr,max(abs(expected-np.array(z['values']))))
 assert np.allclose(expected,z['values'],rtol=1e-12,atol=1e-12)
 A,B,C,H=expected
 for i,y in enumerate(z['series'][0]):
  t=i*.05
  # evaluate bending via forces on RIGHT of cut; subtract distributed resultant to right of cut
  val=C*(5-t)+B*max(2-t,0)-p*max(3+x-t,0)-w*max(3-t,0)**2/2
  assert abs(y-val)<1e-10,(c,t,y,val)
 assert max(abs(v) for _,v in z['rows'])<1e-10
print(len(cases),'independent linear equilibrium cases, 101 bending stations each; max reaction error',maxerr)
