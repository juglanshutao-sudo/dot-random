import sys,json,math,subprocess,csv,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
# Peak-normalized norms avoid overflow under very unstable configurations.
def rms(v):
  k=np.max(np.abs(v));return 0 if k==0 else k*np.sqrt(np.mean((v/k)**2))
# Module-driven data only; reference uses sine eigenvectors of discrete Laplacian and sparse matrix recurrence.
cases=[dict(N=N,r=r,T=T,eps=e) for N,r,T,e in [(8,.5,.025,.001),(8,.51,.1,.01),(8,.52,.1,.01),(8,.1,.001,0),(64,.8,.1,.01),(64,.8,.1,0),(64,.1,.1,.01),(64,.499,.1,0),(32,.3,.0173,.01),(32,.7,.001,.001),(9,.51,.1,.001),(15,.6,.043,.005)]]
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.run(x))))"
def run(cases):
 return json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
def check(c,d):
 N,r,T,e=(c[k] for k in ['N','r','T','eps'])
 x=np.arange(N+1)/N;step=r/N**2
 lo=np.sin(np.pi*x);hi=np.sin((N-1)*np.pi*x)
 lo[[0,-1]]=hi[[0,-1]]=0
 # Actual exact discrete mode eigenvalues, independently constructed Laplacian.
 L=np.diag(np.full(N-1,-2.))+np.diag(np.ones(N-2),1)+np.diag(np.ones(N-2),-1)
 eig=np.linalg.eigvalsh(L)
 assert np.allclose(np.sort(d['factors']),np.sort(1+r*eig),atol=2e-14)
 assert abs(max(abs(1+r*eig))-d['gmax'])<2e-14
 assert abs(-2/min(eig)-d['limit'])<2e-14
 assert abs(step-d['dt'])<1e-15
 last=None;tl=0;al=ah=1.;worst=0
 for j,frame in enumerate(d['frames']):
  t=frame['t'];dt=frame['dt'];u=np.array(frame['u'],dtype=float);exact=lo*np.exp(-np.pi**2*t)+e*hi*np.exp(-((N-1)*np.pi)**2*t)
  assert u[0]==u[-1]==0 and np.all(np.isfinite(u)) and frame['rmse'] is not None
  assert np.allclose(frame['e'],exact,atol=2e-14,rtol=2e-14)
  err=rms(u[1:-1]-exact[1:-1]);assert abs(frame['rmse']-err)<=2e-13*max(1,err)
  assert abs(np.max(abs(u))-frame['max'])<=1e-14*max(1,np.max(abs(u)))
  if j:
   assert 0<dt<=step*(1+1e-12) and abs(t-tl-dt)<=2e-15
   rr=dt*N**2;ref=last[1:-1]+rr*(L@last[1:-1]);scale=max(1,np.max(abs(ref)))
   assert np.max(abs(ref-u[1:-1]))<=5e-14*scale
   al*=1-4*rr*math.sin(math.pi/(2*N))**2;ah*=1-4*rr*math.sin((N-1)*math.pi/(2*N))**2
  # In stable regime or seeded unstable high mode, compare global exact modal evolution.
  if r<=d['limit'] or e>0:
   ref=lo*al+e*hi*ah
   re=np.max(abs(u-ref))/max(1,np.max(abs(ref)));worst=max(re,worst)
   assert re<2e-9,(c,j,re)
  last=u;tl=t
 assert tl==T
 return worst
out=run(cases)
print('12 boundary trajectories; independently verified spectrum, update, modal solution (roundoff-caveat unseeded unstable), exact reference and scaled RMS; max normalized error',max(check(c,d) for c,d in zip(cases,out)))
# Archive schema will be checked when frozen.
arc=list(csv.DictReader((p/'evidence/experiment.csv').open()))
assert len(arc)==20
ac=[dict(N=int(r['N']),r=float(r['r']),T=.1,eps=1e-6) for r in arc]
for c,d,a in zip(ac,run(ac),arc):
 check(c,d)
 frame=d['frames'][-1]
 for key,v in [('dt',d['dt']),('finite_limit',d['limit']),('max_amplification',d['gmax']),('steps',len(d['frames'])-1),('T',frame['t']),('rmse',frame['rmse']),('max_abs',frame['max'])]:
  assert abs(float(a[key])-v)<=1e-13*max(1,abs(v)),(key,a[key],v)
print('20 archived cases verified each timestep and archive endpoint data, finite stability threshold and actual unstable growth.')
