from pathlib import Path
import json,csv,subprocess
import numpy as np
from scipy.linalg import solve_banded
root=Path(__file__).parent
grid=[dict(a=a,period=per,depth=d,n=n)for a,per in [(0.1,1),(.8,60),(10,3600)] for d in [0,.15,.5,1,2,3,4] for n in [16,32,80,160,320]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))',json.dumps(grid)],cwd=root))
rows=[]
for p,result in zip(grid,out):
 n=p['n'];h=8/n
 # independent SciPy banded complex system; unknowns at interior nodes
 A=np.zeros((3,n-1),complex);A[0,1:]=1;A[1,:]=-2-2j*h*h;A[2,:-1]=1;rhs=np.zeros(n-1,complex);rhs[0]=-1
 v=np.r_[1+0j,solve_banded((1,1),A,rhs),0+0j]
 d=p['depth'];pos=d/h;i=int(pos);u=(1-(pos-i))*v[i]+(pos-i)*v[i+1]
 exact=np.exp(-(1+1j)*d);phase=np.angle(u);phase+=2*np.pi*round((-d-phase)/(2*np.pi))
 assert abs(result['values'][2]-abs(u))<2e-12
 assert abs(result['rows'][1][1]-phase)<2e-12
 rows.append([p['a'],p['period'],d,n,abs(exact),abs(u),phase,abs(abs(u)-abs(exact)),abs(phase+d),abs(result['values'][2]-abs(u))])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['alpha','period','depth_delta','n','analytic_amp','scipy_amp','scipy_phase','analytic_amp_error','analytic_phase_error','browser_model_amp_error']);w.writerows(rows)
report={'grid_cases':len(rows),'scope':'finite truncated interval z=0..8; independent SciPy banded solve and interpolation','max_by_n':{str(n):{'amp_error':max(r[-3] for r in rows if r[3]==n),'phase_error_rad':max(r[-2] for r in rows if r[3]==n)}for n in [16,32,80,160,320]}}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'independent scipy grid cases',report)
