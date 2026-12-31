from pathlib import Path
import json,subprocess,hashlib,sys,random,numpy as np,math
d=next(Path(__file__).resolve().parents[4].glob('p867-*'))
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[1]
rng=random.Random(867)
cases=[dict(code=i,r=r) for r in [.1,1,2,10]+[rng.uniform(.1,10) for _ in range(30)] for i in range(16)]
script="const {solve}=require(process.argv[1]);const fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(solve)))"
out=json.loads(subprocess.check_output(['node','-e',script,str(d/'model.js')],input=json.dumps(cases).encode()))
maxerr=0.
# Derive conductance stamping from edge list, and solve independent system for open/loaded voltage and equivalent resistance.
for c,z in zip(cases,out):
 code,r=c['code'],c['r']
 def system(code,r=None):
  G=np.zeros((4,4));b=np.zeros(4)
  for i in range(3):
   edge=np.eye(4)[i]-np.eye(4)[i+1];G+=np.outer(edge,edge)
  for i in range(4):
   G[i,i]+=.5;b[i]+=.5*((code>>(3-i))&1)
  G[3,3]+=.5
  if r is not None:G[0,0]+=1/r
  return G,b
 Go,bo=system(code);G,b=system(code,r);opened=np.linalg.solve(Go,bo)[0];loaded=np.linalg.solve(G,b);rth=np.linalg.solve(Go,[1,0,0,0])[0]
 assert np.allclose(z['nodes'],loaded,rtol=1e-12,atol=1e-12)
 assert np.allclose(z['values'],[opened,loaded[0],rth,r/(r+1)/16],rtol=1e-12,atol=1e-12)
 for i in range(16):
  A,B=system(i,r);v=np.linalg.solve(A,B)[0];maxerr=max(maxerr,abs(z['series'][1][i]-v));assert abs(z['series'][1][i]-v)<1e-12
  assert abs(z['series'][0][i]-i/16)<1e-12
 assert max(abs(G@loaded-b))<1e-12
print(len(cases),'independent conductance stamping, open/load and injected test current equivalent; all 16 outputs each; max abs error',maxerr)
