import json,math,csv,numpy as np
from scipy.fft import dst,idst
rows=json.load(open('evidence/experiment.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==16
maxdiff=0;maxres=0;maxvec=0
for r,c in zip(rows,cs):
 N=r['N'];n=N-1;ev=4*N*N*np.sin(np.arange(1,N)*np.pi/(2*N))**2
 x=np.ones(n) if r['initial']=='uniform' else np.arange(1,N,dtype=float);x/=np.linalg.norm(x)
 coef=dst(x,type=1,norm='ortho')
 for j,t in enumerate(r['trace']):
  assert t['k']==j
  # analytic eigenspace after k exact inverse powers, avoiding matrix inverse recurrence
  csj=coef*(ev[0]/ev)**j;csj/=np.linalg.norm(csj)
  lam=sum(csj**2*ev);res=np.linalg.norm((ev-lam)*csj)
  er=abs(lam-t['lambda']);rr=abs(res-t['residual']);maxdiff=max(maxdiff,er);maxres=max(maxres,rr)
  assert er<1e-7 and rr<1e-7
  if j+1<len(r['trace']):assert t['residual']>r['tol']
 rv=np.array(r['unitVector']);xx=idst(csj,type=1,norm='ortho');ve=min(np.linalg.norm(rv-xx),np.linalg.norm(rv+xx));maxvec=max(maxvec,ve);assert ve<1e-11
 assert abs(np.linalg.norm(rv)-1)<1e-13
 # evaluate actual vector differential residual independently with pad
 Aq=(2*rv-np.pad(rv,(1,0))[:-1]-np.pad(rv,(0,1))[1:])*N*N
 lam=rv@Aq;res=np.linalg.norm(Aq-lam*rv)
 assert abs(lam-r['lambda'])<1e-7 and abs(res-r['residual'])<1e-7
 assert abs(r['exact']-math.pi**2)<1e-14 and abs(r['discrete']-ev[0])<1e-12
 assert r['error']==abs(r['lambda']-r['exact']) and r['spectralError']==abs(r['lambda']-r['discrete'])
 assert np.allclose(r['shape'],np.r_[0,rv/max(abs(rv)),0],rtol=0,atol=1e-14)
 assert r['status']==('converged' if r['residual']<=r['tol'] else 'cap') and (r['status']!='cap' or r['steps']==r['cap'])
 assert c['status']==r['status'] and int(c['steps'])==r['steps']
print('PASS 16 complete independent analytic DST spectral inverse trajectories; lambda/residual/vector deltas',maxdiff,maxres,maxvec)
