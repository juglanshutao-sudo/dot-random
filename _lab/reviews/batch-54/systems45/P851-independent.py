from pathlib import Path
import json,subprocess,hashlib,sys,random,numpy as np,math
d=next(Path(__file__).resolve().parents[4].glob('p851-*'))
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[1]
rng=random.Random(851)
cases=[dict(a=a,b=b,c=c) for a in [.1,1,10] for b in [.1,1,10] for c in [.1,1,10]]+[dict(a=rng.uniform(.1,10),b=rng.uniform(.1,10),c=rng.uniform(.1,10)) for _ in range(300)]
script="const {solve}=require(process.argv[1]);const fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(solve)))"
out=json.loads(subprocess.check_output(['node','-e',script,str(d/'model.js')],input=json.dumps(cases).encode()))
maxerr=0.
for c,z in zip(cases,out):
 a,b,c=c['a'],c['b'],c['c']
 # Kirchhoff conductance Schur complement of central node
 g=np.array([[1/a,0,-1/a],[0,1/b,-1/b],[-1/a,-1/b,1/a+1/b+1/c]])
 Y=g[:2,:2]-np.outer(g[:2,2],g[2,:2])/g[2,2]
 Z=np.linalg.inv(Y)
 vals=z['values'];expected=[Z[0,0],Z[1,1],Z[0,1],np.linalg.det(Z)]
 assert np.allclose(vals,expected,rtol=1e-12,atol=1e-12)
 rows=[v for _,v in z['rows']]
 assert np.allclose(rows[:6],[Y[0,0],Y[1,1],Y[0,1],sum(Y[0]),sum(Y[1]),-Y[0,1]],rtol=1e-12,atol=1e-12)
 assert rows[6]<1e-12 and np.min(np.linalg.eigvalsh(Y))>0
 for i in range(101):
  angle=2*math.pi*i/100;v=np.array([math.cos(angle),math.sin(angle)])
  truth=v@Y@v
  for series in z['series']:
   maxerr=max(maxerr,abs(series[i]-truth));assert abs(series[i]-truth)<1e-10
print(len(cases),'independent KCL Schur complements, 101 unit-circle power samples; max abs error',maxerr)
