import json,csv,subprocess
from pathlib import Path
import numpy as np
root=Path(__file__).parent
grid=[dict(s=s,t=t,L=L,n=n)for s in [.5,1,2]for t in [0,1,3,6]for L in [5,10,16]for n in [64,128,256]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(p=>{let a=solve(p);return {values:a.values,density:a.density}})))',json.dumps(grid)],cwd=root))
rows=[]
for p,a in zip(grid,out):
 s,t,L,n=[p[k]for k in ['s','t','L','n']];dx=2*L/n;x=-L+dx*np.arange(n)
 psi=np.exp(-x*x/(4*s*s));psi/=np.sqrt(np.sum(psi*psi)*dx);k=2*np.pi*np.fft.fftfreq(n,dx)
 rho=np.abs(np.fft.ifft(np.fft.fft(psi)*np.exp(-.5j*k*k*t)))**2
 std=s*np.sqrt(1+(t/(2*s*s))**2);ana=np.exp(-x*x/(2*std*std))/(np.sqrt(2*np.pi)*std);err=np.sum(np.abs(rho-ana))*dx
 diff=np.max(np.abs(rho-a['density']));assert diff<1e-11;assert abs(err-a['values'][3])<1e-11;assert abs(np.sum(rho)*dx-a['values'][2])<1e-11
 rows.append([s,t,L,n,std,float(np.sqrt(np.sum(rho*x*x)*dx)),float(err),float(diff)])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['sigma','time','L','N','analytic_sigma','periodic_rms','analytic_L1_sample','JS_numpy_density_maxdiff']);w.writerows(rows)
report={'grid_cases':len(rows),'max_js_numpy_diff':max(r[-1]for r in rows),'max_analytic_L1_by_domain':{str(L):max(r[-2]for r in rows if r[2]==L)for L in [5,10,16]},'scope':'finite periodic spectral grid vs infinite-space analytic density; no global guarantee'}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'independent NumPy FFT case checks',report)
