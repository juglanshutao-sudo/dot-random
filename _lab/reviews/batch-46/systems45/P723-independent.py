from pathlib import Path
import numpy as np, json, subprocess, pathlib, math, hashlib
d=(Path(__file__).resolve().parents[4]/'p723-passive-rc-lead-lag')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='330d54d753b6857b31b4320a290da672ab934f908b4603f5526050a4cf67af95'
rng=np.random.default_rng(723)
cases=[dict(r1=float(a),c1=float(b),r2=float(c),c2=float(e),freq=float(f)) for a,b,c,e,f in zip(*[rng.uniform(1,100,500),rng.uniform(1,1000,500),rng.uniform(1,100,500),rng.uniform(1,1000,500),10**rng.uniform(0,5,500)])]
cases += [dict(r1=10,c1=20,r2=5,c2=40,freq=v) for v in [1,1000,100000]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model'); console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 r1,c1,r2,c2,f=(c[key] for key in ['r1','c1','r2','c2','freq'])
 z1=1/(1/(r1*1000)+1j*2*np.pi*f*c1*1e-9)
 z2=1/(1/(r2*1000)+1j*2*np.pi*f*c2*1e-9)
 h=z2/(z1+z2)
 np.testing.assert_allclose(r['values'][:2],[abs(h),np.angle(h,deg=True)],rtol=1e-10,atol=1e-10)
 assert 0<r['values'][0]<1
print('503 independent complex impedance dividers: magnitude and phase match')
