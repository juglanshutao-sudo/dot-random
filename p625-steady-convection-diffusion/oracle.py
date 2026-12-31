import json,csv
import numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent/'evidence';data=json.loads((p/'experiment.json').read_text());out=[]
for a in data:
 N,Pe,p0=a['N'],a['Pe'],a['p'];h=np.linspace(0,1,N+1);ex=h if Pe==0 else np.expm1(Pe*h)/np.expm1(Pe)
 dif=max(abs(ex-np.array(a['ex'])))
 for key,l,d,u in [('ce',-1-p0/2,2,-1+p0/2),('up',-1-p0,2+p0,-1)]:
  mat=np.diag([d]*(N-1))+np.diag([l]*(N-2),-1)+np.diag([u]*(N-2),1);rhs=np.zeros(N-1);rhs[-1]=-u
  z=np.r_[0.,np.linalg.solve(mat,rhs),1.];delta=float(max(abs(z-np.array(a[key]))));dif=max(dif,delta)
  assert abs(max(abs(z-ex))-a['errC' if key=='ce' else 'errU'])<1e-10
 assert dif<1e-10
 out.append([Pe,N,a['errC'],a['errU'],a['nonC'],a['nonU'],float(dif)])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Pe','N','central_error','upwind_error','central_nonmonotone','upwind_nonmonotone','oracle_max_difference']);w.writerows(out)
print('PASS',len(out),'independent dense systems pairs, node count',sum(r[1]+1 for r in out),'max difference',max(r[-1] for r in out),'nonmonotone central/upwind',sum(r[4] for r in out),sum(r[5] for r in out))
