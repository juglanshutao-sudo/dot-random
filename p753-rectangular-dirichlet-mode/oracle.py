import json,csv,subprocess
from pathlib import Path
import numpy as np
from scipy.sparse import diags,eye,kron
from scipy.sparse.linalg import spsolve
root=Path(__file__).parent
grid=[dict(h=h,m=m,n=n,x=x,y=y)for h in [.5,1,2] for m in [1,2,3] for n in [8,16,32,64] for x,y in [(.3,.4),(.41,.92),(.75,.75)]]
out=json.loads(subprocess.check_output(['node','-e','const {solve}=require("./model.js");console.log(JSON.stringify(JSON.parse(process.argv[1]).map(solve)))',json.dumps(grid)],cwd=root))
cache={};rows=[]
for p,a in zip(grid,out):
 h,m,n,x,y=[p[k]for k in ['h','m','n','x','y']]
 key=(h,m,n)
 if key not in cache:
  k=m*np.pi;D=diags([np.ones(n-2),-2*np.ones(n-1),np.ones(n-2)],[-1,0,1]);I=eye(n-1);A=(kron(I,D)*n*n+kron(D,I)*(n*n/(h*h))).tocsc()
  rhs=np.zeros((n-1,n-1));rhs[-1,:]=-np.sin(k*np.arange(1,n)/n)*n*n/(h*h)
  v=np.zeros((n+1,n+1));v[-1,:]=np.sin(k*np.arange(n+1)/n);v[-1,0]=v[-1,-1]=0;v[1:-1,1:-1]=spsolve(A,rhs.ravel()).reshape(n-1,n-1)
  gx,gy=np.meshgrid(np.arange(n+1)/n,np.arange(n+1)/n)
  analytic=np.sin(k*gx)*np.sinh(k*h*gy)/np.sinh(k*h);err=np.max(np.abs(v-analytic));cache[key]=(v,err)
 v,err=cache[key];xi=x*n;yi=y*n;i=int(xi);j=int(yi);dx=xi-i;dy=yi-j
 interp=v[j,i]*(1-dx)*(1-dy)+v[j,i+1]*dx*(1-dy)+v[j+1,i]*(1-dx)*dy+v[j+1,i+1]*dx*dy
 assert abs(a['values'][1]-interp)<1e-10
 assert abs(a['values'][3]-err)<1e-10
 rows.append([h,m,n,x,y,float(interp),a['values'][1],float(err),a['values'][2],a['rows'][0][1]])
with (root/'evidence/reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['H','m','N','x','y','scipy_sparse_bilinear','node_separated_discrete','node_max_error','selected_error','residual']);w.writerows(rows)
report={'grid_cases':len(rows),'independent_2d_systems':len(cache),'max_node_error_by_n':{str(n):max(r[-3] for r in rows if r[2]==n) for n in [8,16,32,64]},'scope':'finite harmonic modes, direct sparse 2D solves, not global error guarantee'}
(root/'evidence/experiment.json').write_text(json.dumps(report,indent=2))
print('PASS',len(rows),'SciPy full 2D sparse reference checks',report)
