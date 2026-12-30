
from pathlib import Path
import json,numpy as np
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())['data']
r=.4+np.arange(601)*.002;mx=0;mp=0
for a in rows:
 z,mu,f,d=(a[k] for k in ['z','mu','f','d'])
 mat=np.zeros((len(r),2,2),complex);c=mu*f*f+1j*2*mu*d*f*r
 mat[:,0,0]=1-r*r+1j*2*z*r+c
 mat[:,0,1]=-c;mat[:,1,0]=-c;mat[:,1,1]=c-mu*r*r
 rhs=np.zeros((len(r),2,1),complex);rhs[:,0,0]=1
 q=np.linalg.solve(mat,rhs)[:,:,0];p=np.abs(q[:,0]);delta=float(np.max(np.abs(p-a['samples'])));assert delta<1e-10,(a['mu'],delta);mx=max(mx,delta)
 assert abs(float(p.max())-a['peak'])<1e-10
 assert abs(float(r[np.argmax(p)])-a['peakR'])<1e-10
 for v in a['probes']:
  i=v['i'];err=max(abs(q[i,0]-complex(*v['x'])),abs(q[i,1]-complex(*v['y'])));assert err<1e-9;mp=max(mp,err)
print('PASS',len(rows),'independent physical mass matrix sweeps,',len(rows)*len(r),'points; max amplitude difference',mx,'complex probe difference',mp)
