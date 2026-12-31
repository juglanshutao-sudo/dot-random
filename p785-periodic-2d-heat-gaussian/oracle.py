from pathlib import Path
import json,csv,subprocess
import numpy as np
root=Path(__file__).parent
grid=[dict(sx=sx,sy=sy,a=a,t=t,L=L,n=n)for sx,sy,a in [(.5,2,.5),(1,1,1),(2,.7,2)]for t in [0,1,5]for L in [4,8,12]for n in [32,64]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(p=>{let a=solve(p);return {values:a.values,field:a.field}})))',json.dumps(grid)],cwd=root))
rows=[]
for p,a in zip(grid,out):
 sx,sy,alpha,t,L,n=[p[k]for k in ['sx','sy','a','t','L','n']];dx=2*L/n;x=-L+dx*np.arange(n);X,Y=np.meshgrid(x,x)
 initial=np.exp(-.5*(X**2/sx**2+Y**2/sy**2));initial/=np.sum(initial)*dx**2
 k=2*np.pi*np.fft.fftfreq(n,dx);kx,ky=np.meshgrid(k,k)
 u=np.fft.ifft2(np.fft.fft2(initial)*np.exp(-alpha*t*(kx*kx+ky*ky))).real
 wx=np.sqrt(sx*sx+2*alpha*t);wy=np.sqrt(sy*sy+2*alpha*t);ana=np.exp(-.5*(X*X/(wx*wx)+Y*Y/(wy*wy)))/(2*np.pi*wx*wy)
 err=np.sum(np.abs(u-ana))*dx**2;diff=np.max(np.abs(u-a['field']))
 assert diff<1e-11
 assert abs(err-a['values'][3])<1e-11
 assert abs(np.sum(u)*dx**2-a['values'][2])<1e-11
 rows.append([sx,sy,alpha,t,L,n,float(err),float(diff),float(np.sum(u)*dx**2)])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['sx','sy','alpha','time','L','N','analytic_L1_sample','JS_numpy_maxdiff','total_heat']);w.writerows(rows)
report={'grid_cases':len(rows),'max_JS_numpy_difference':max(r[-2]for r in rows),'max_infinite_analytic_l1_by_L':{str(L):max(r[-3]for r in rows if r[4]==L)for L in [4,8,12]},'scope':'finite 2D periodic samples vs infinite plane Gaussian, no universal bounds'}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'independent NumPy 2D FFT references',report)
