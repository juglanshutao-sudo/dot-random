import json,csv,math,numpy as np
from scipy.integrate import solve_ivp
r=json.load(open('evidence/experiment.json'));refs={}
for mu in sorted({q['mu'] for q in r}):
 def fun(t,u):return [u[1],mu*(1-u[0]**2)*u[1]-u[0]]
 def e(t,u):return u[0]
 e.direction=1
 # independent implicit high-order collocation, distinct from author's DOP853.
 z=solve_ivp(fun,(0,100),[2,0],method='Radau',rtol=2e-10,atol=2e-12,t_eval=[12],events=e)
 assert z.success
 refs[mu]=(z.y[:,0],np.diff(z.t_events[0])[-1])
errs=[]
for q in r:
 ref,T=refs[q['mu']];err=np.linalg.norm(ref-q['probe']);per=abs(T-q['period'])
 assert math.isclose(q['period'],q['events'][-1]-q['events'][-2],abs_tol=1e-12)
 if q['h']==.00625:assert err<.0001 and per<.0002
 errs.append((q['mu'],q['h'],err,per))
for mu in refs:
 a=sorted([x for x in errs if x[0]==mu],key=lambda x:-x[1]);assert all(a[i][2]>a[i+1][2] for i in range(3))
print('PASS',len(r),'archived RK4 probes and late periods via independent implicit Radau collocation; max finest errors',max(x[2] for x in errs if x[1]==.00625),max(x[3] for x in errs if x[1]==.00625))
