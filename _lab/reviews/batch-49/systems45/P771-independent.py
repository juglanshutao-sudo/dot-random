from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.integrate import solve_ivp
d=(Path(__file__).resolve().parents[4]/'p771-periodic-rc-rectangle')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='f92e8b537080dea8e3d4e70698b82cb89dc085f9f597df67f378c5b99aa7b831'
rng=np.random.default_rng(771)
cases=[dict(period=float(p),d=float(d),phase=float(f)) for p,d,f in zip(*[np.exp(rng.uniform(np.log(.05),np.log(20),120)),rng.uniform(.05,.95,120),rng.uniform(0,1,120)])]
cases += [dict(period=p,d=d,phase=f) for p in [.05,20] for d in [.05,.95] for f in [0,d,1]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 T,d,phase=(c[k] for k in ['period','d','phase'])
 # Integrate piecewise physical ODE, including integral state, and solve periodicity by numeric shooting.
 def flow(v,dt,U):
  if dt==0:return np.array([v,0.])
  return solve_ivp(lambda t,y:[U-y[0],y[0]],(0,dt),[v,0.],rtol=1e-11,atol=1e-13,method='DOP853').y[:,-1]
 def cycle(v):
  high=flow(v,T*d,1);low=flow(high[0],T*(1-d),0);return low[0]
 v0=cycle(0);v1=cycle(1);low=v0/(1-(v1-v0))
 hi=flow(low,T*d,1);end=flow(hi[0],T*(1-d),0)
 at=flow(low,phase*T,1)[0] if phase<=d else flow(hi[0],(phase-d)*T,0)[0]
 np.testing.assert_allclose(r['values'],[low,hi[0],hi[0]-low,at],rtol=1e-9,atol=2e-9)
 np.testing.assert_allclose([r['rows'][0][1],end[0]],[ (hi[1]+end[1])/T,low],rtol=1e-9,atol=2e-9)
 assert abs(r['rows'][0][1]-d)<1e-10 and r['rows'][3][1]<1e-10
print('132 independent piecewise numerical ODE shooting cases and mean integration passed')
