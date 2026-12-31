from pathlib import Path
import json,subprocess,hashlib,sys,random,numpy as np,math
d=next(Path(__file__).resolve().parents[4].glob('p866-*'))
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[1]
rng=random.Random(866)
cases=[dict(m=m,x=x,y=y) for m in [.1,1,5] for x in [-1,0,1] for y in [.2,1,2]]+[dict(m=rng.uniform(.1,5),x=rng.uniform(-1,1),y=rng.uniform(.2,2)) for _ in range(300)]+[dict(m=2,x=0,y=math.sqrt(2))]
script="const {solve}=require(process.argv[1]);const fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(solve)))"
out=json.loads(subprocess.check_output(['node','-e',script,str(d/'model.js')],input=json.dumps(cases).encode()))
maxerr=0.
for c,z in zip(cases,out):
 m,x,y=c['m'],c['x'],c['y'];a=np.array([[-1,0],[1,0],[x,y]],float);weights=np.array([1,1,m]);center=np.average(a,axis=0,weights=weights)
 delta=a-center;cov=(delta.T*weights)@delta;I=np.trace(cov)*np.eye(2)-cov;ev,vec=np.linalg.eigh(I)
 expected=[*center,*ev];assert np.allclose(z['values'],expected,rtol=1e-12,atol=1e-12)
 maxerr=max(maxerr,max(abs(np.array(z['values'])-expected)))
 if ev[1]-ev[0] > 1e-10:
  t=z['ang'];axis=np.array([math.cos(t),math.sin(t)])
  assert np.linalg.norm(I@axis-ev[1]*axis)<1e-10
 else: assert z['ang'] is None
 for i,v in enumerate(z['series'][0]):
  t=math.pi*i/100;axis=np.array([math.cos(t),math.sin(t)])
  assert abs(v-axis@I@axis)<1e-10
 assert np.allclose(z['series'][1],ev[1]) and np.allclose(z['series'][2],ev[0])
 rows=dict(z['rows']);assert abs(rows['垂直轴 Izz']-np.trace(I))<1e-10
 assert abs(rows['原点 Izz 减质心 Izz']-sum(weights)*np.dot(center,center))<1e-10
print(len(cases),'independent weighted covariance/eigensystem; axis residual and 101 direct moments per case; max component error',maxerr)
