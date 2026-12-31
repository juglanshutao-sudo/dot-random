from pathlib import Path
import json,csv,subprocess
import numpy as np
from scipy.optimize import root
rootpath=Path(__file__).parent
grid=[dict(b=b,n=n,x=x)for b in [-.8,-.4,0,.5,2,3]for n in [4,8,16,32,64]for x in [.25,.66]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))',json.dumps(grid)],cwd=rootpath))
cache={};rows=[]
for p,a in zip(grid,out):
 b,n,x=[p[k]for k in ['b','n','x']]
 if (b,n) not in cache:
  def fv(t):
   T=np.r_[0,t,1];k=1+b*T;F=2*k[1:]*k[:-1]/(k[1:]+k[:-1]);return n*F*np.diff(T)
  sol=root(lambda t:np.diff(fv(t)),np.arange(1,n)/n,tol=1e-11);T=np.r_[0,sol.x,1];flux=fv(sol.x)
  assert np.max(np.abs(np.diff(flux)))<1e-9
  U=(1+b/2)*np.arange(n+1)/n;exact=2*U/(1+np.sqrt(1+2*b*U));err=max(abs(T-exact));cache[(b,n)]=(T,flux,err)
 T,flux,err=cache[(b,n)];diff=max(abs(T-a['nodes']))
 assert diff<1e-9
 assert abs(a['values'][3]-np.mean(flux))<1e-9
 assert abs(a['rows'][0][1]-err)<1e-9
 rows.append([b,n,x,float(err),float(np.mean(flux)),float(diff),a['rows'][3][1]])
with (rootpath/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['beta','N','x','max_node_error','root_flux','JS_root_max_node_diff','Picard_iters']);w.writerows(rows)
report={'grid_cases':len(rows),'independent_nonlinear_systems':len(cache),'max_node_error_by_N':{str(n):max(r[3]for r in rows if r[1]==n)for n in [4,8,16,32,64]},'max_JS_root_node_difference':max(r[5]for r in rows),'scope':'finite grid harmonic-average nonlinear flux equations; no universal bounds'}
(rootpath/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'independent SciPy nonlinear residual roots',report)
