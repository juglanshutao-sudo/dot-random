import json,csv
import numpy as np
from scipy.integrate import solve_ivp
from pathlib import Path
p=Path(__file__).resolve().parent/'evidence'
data=json.loads((p/'experiment.json').read_text())
out=[]
for mu in sorted(set(a['mu'] for a in data)):
 def fun(t,q):x,v=q;return [v,mu*(1-x*x)*v-x]
 def event(t,q):return q[0]
 event.direction=1
 def go(tol):
  return solve_ivp(fun,[0,100],[2,0],method='DOP853',rtol=tol,atol=tol*.01,t_eval=[12,100],events=event)
 a,b=go(1e-11),go(2.3e-13)
 assert a.success and b.success
 ref=b.y[:,0];ev=b.t_events[0];T=ev[-1]-ev[-2]
 assert np.linalg.norm(ref-a.y[:,0])<1e-8
 for r in [x for x in data if x['mu']==mu]:
  err=float(np.linalg.norm(np.array(r['probe'])-ref));per=abs(r['period']-T)
  out.append([mu,r['h'],float(ref[0]),float(ref[1]),T,err,per])
  if r['h']==.00625:assert err<.0001 and per<.0002,(mu,err,per)
 for i in range(3):assert out[-4+i][5]>out[-3+i][5],out[-4:]
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['mu','h','reference_x12','reference_v12','reference_period','state_error','period_error']);w.writerows(out)
print('PASS',len(out),'independent DOP853 comparisons; max finest state error',max(r[5] for r in out if r[1]==.00625),'max finest period error',max(r[6] for r in out if r[1]==.00625))
