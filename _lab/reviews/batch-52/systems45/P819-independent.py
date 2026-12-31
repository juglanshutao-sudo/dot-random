from pathlib import Path
import numpy as np,json,subprocess,pathlib,math,hashlib
from scipy.integrate import solve_ivp
d=(Path(__file__).resolve().parents[4]/'p819-ideal-relaxation-threshold-cycle')
assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()=='f4231232da6bc4af9047de0af741f5e0aca263e54e9031586490fc4fa477f369'
rng=np.random.default_rng(819)
cases=[dict(lo=float(l),hi=float(h),phase=float(p)) for l,h,p in zip(*[rng.uniform(.05,.45,120),rng.uniform(.55,.95,120),rng.uniform(0,1,120)])]
cases += [dict(lo=l,hi=h,phase=p) for l,h in [(.05,.95),(.45,.55),(.2,.8)] for p in [0,.5,1]]
out=json.loads(subprocess.check_output(['node','-e',"const {solve}=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))",json.dumps(cases)],cwd=d))
for c,r in zip(cases,out):
 l,h,p=(c[key] for key in ['lo','hi','phase'])
 def seg(y,target,u,direction):
  def event(t,z):return z[0]-target
  event.terminal=True;event.direction=direction
  return solve_ivp(lambda t,z:[u-z[0]],(0,10),[y],events=event,dense_output=True,rtol=1e-11,atol=1e-13,method='DOP853')
 H=seg(l,h,1,1);L=seg(h,l,0,-1);th=H.t_events[0][0];tl=L.t_events[0][0];T=th+tl;D=th/T;at=H.sol(p*T)[0] if p<D else L.sol(p*T-th)[0]
 np.testing.assert_allclose(r['values'],[T,th,tl,D],rtol=1e-9,atol=1e-9);np.testing.assert_allclose(r['rows'][0][1],at,rtol=1e-9,atol=1e-9)
 if abs(p-D)>1e-8:assert r['rows'][1][1]==int(p<D or p==1)
 assert abs(r['rows'][2][1])<1e-12 and abs(r['rows'][3][1])<1e-12
 assert r['series'][1][-1]==1 and r['series'][1][0]==1
 assert all(x==int(i==160 or i/160<r['values'][3]) for i,x in enumerate(r['series'][1]))
 assert abs(r['series'][0][-1]-l)<1e-12
print('129 independent numerical ODE event-triggered threshold cycles; dwell, phase, duty match')
