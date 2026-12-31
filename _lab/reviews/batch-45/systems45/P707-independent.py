from pathlib import Path
import numpy as np, json, subprocess, pathlib, math, hashlib
d=(Path(__file__).resolve().parents[4]/'p707-ideal-opamp-bias-offset')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='c1cf56f1a652bba489635f38ac26b305e8b7ae3df387f333301d3a4028da7214'
rng=np.random.default_rng(305);cases=[dict(r1=float(a),rf=float(b),rb=float(c),ip=float(i),im=float(m),vin=float(v)) for a,b,c,i,m,v in zip(*[rng.uniform(1,100,500),rng.uniform(1,1000,500),rng.uniform(0,1000,500),rng.uniform(-1,1,500),rng.uniform(-1,1,500),rng.uniform(-100,100,500)])]
cases+=[dict(r1=1,rf=1000,rb=0,ip=-1,im=1,vin=-100),dict(r1=100,rf=1,rb=1000,ip=1,im=-1,vin=100)]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model'); console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 r1,rf,rb,ip,im,v=(c[k] for k in ('r1','rf','rb','ip','im','vin'))
 def solve(b,i=ip,m=im):
  # unknown vp, vm, vo: vp=-b*ip, vm=vp, KCL currents into vm
  return np.linalg.solve([[1,0,0],[1,-1,0],[0,-1/r1-1/rf,1/rf]],[-b*i,0,m-v/r1])[2]
 vo=solve(rb); ideal=solve(0,0,0)
 np.testing.assert_allclose(r['values'],[vo,solve(0)-ideal,vo-ideal,solve(1/(1/r1+1/rf))-ideal],rtol=1e-10,atol=1e-9)
 assert abs(r['rows'][3][1])<1e-9
print('502 independent 3x3 nodal-system cases: output and three offset modes agree')
