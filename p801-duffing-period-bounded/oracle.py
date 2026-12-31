import csv,json,subprocess
from pathlib import Path
import numpy as np
from scipy.special import ellipk
from scipy.integrate import solve_ivp
root=Path(__file__).parent
grid=[dict(q=q,n=n,dt=dt)for q in [-.95,-.8,-.5,-.2,0,.2,.5,1,2,3]for n in [16,64,256]for dt in [.005,.025,.1]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))',json.dumps(grid)],cwd=root))
rows=[];cache={}
for p,a in zip(grid,out):
 q,n,dt=[p[k]for k in ['q','n','dt']]
 ref=4*ellipk(-q/(2+q))/np.sqrt(1+q/2)
 if q not in cache:
  def event(t,y):return y[0]
  event.terminal=True;event.direction=-1
  sol=solve_ivp(lambda t,y:(y[1],-y[0]-q*y[0]**3),(0,20),(1,0),events=event,rtol=1e-12,atol=1e-14)
  cache[q]=4*sol.t_events[0][0]
 assert abs(ref-cache[q])<1e-9
 qe=abs(a['values'][0]-ref);re=abs(a['values'][1]-ref)
 if n==256: assert qe<1e-9
 if dt==.005: assert re<1e-5
 rows.append([q,n,dt,float(ref),float(cache[q]),a['values'][0],a['values'][1],a['values'][3],float(qe),float(re),float(abs(a['values'][3]-ref))])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['q','N','dt','scipy_ellipk_period','scipy_event_period','simpson','rk4','perturbation','simpson_error','rk4_error','perturbation_error']);w.writerows(rows)
report={'grid_cases':len(rows),'ellipk_and_event_independent_cases':len(cache),'max_simpson_by_N':{str(n):max(r[-3]for r in rows if r[1]==n)for n in [16,64,256]},'max_RK4_by_dt':{str(dt):max(r[-2]for r in rows if r[2]==dt)for dt in [.005,.025,.1]},'negative_perturbation_count':sum(r[7]<0 for r in rows),'scope':'finite bounded oscillator cases, not global bounds'}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'independent elliptic integral and adaptive ODE event references',report)
