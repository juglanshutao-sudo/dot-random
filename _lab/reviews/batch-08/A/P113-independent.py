import sys,json,subprocess,math,csv,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);arc=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(arc)==12
cases=[dict(N=int(r['N']),C=float(r['C_requested']),T=4,k=2,eps=1e-8) for r in arc]
cases += [dict(N=N,C=C,T=T,k=k,eps=e) for N,C,T,k,e in [(8,.3,.02,1,0),(8,1.2,.02,6,.01),(8,1.01,4,1,.01),(8,1.03,4,6,.01),(64,1.2,4,62,.01),(64,1.2,4,1,0),(64,.3,4,1,.01),(64,1,4,62,.01),(16,.9,.137,5,0),(8,.99,1,2,0)]]
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.run(x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
worst=0
def rms(x):
 scale=np.max(abs(x));return 0. if scale==0 else scale*np.sqrt(np.mean((x/scale)**2))
for i,(p_,d) in enumerate(zip(cases,out)):
 N,C,T,k,eps=(p_[z] for z in ['N','C','T','k','eps']);steps=math.ceil(T*N/C-1e-12);dt=T/steps;Courant=dt*N
 assert d['steps']==steps and abs(d['dt']-dt)<1e-14 and abs(d['C']-Courant)<1e-14
 L=np.diag(np.full(N-1,-2.))+np.diag(np.ones(N-2),1)+np.diag(np.ones(N-2),-1)
 eig=np.linalg.eigvalsh(L);limit=2/np.sqrt(-eig[0]);assert abs(d['limit']-limit)<1e-12
 x=np.arange(N+1)/N;low=np.sin(k*np.pi*x);high=np.sin((N-1)*np.pi*x);low[[0,-1]]=high[[0,-1]]=0
 for r in d['disp']:
  m=r['m'];z=Courant*math.sin(m*math.pi/(2*N));expected=None if z>1 else 2*math.asin(z)/(dt*m*math.pi)
  assert r['ratio'] is None if expected is None else abs(r['ratio']-expected)<1e-12
 prev=None;before=None
 b1=1-2*Courant**2*math.sin(k*math.pi/(2*N))**2;b2=1-2*Courant**2*math.sin((N-1)*math.pi/(2*N))**2
 def modal(b,j):
  if abs(b)<=1:return math.cos(j*math.acos(b))
  return ((-1)**j if b<0 else 1)*math.cosh(j*math.acosh(abs(b)))
 errors=[]
 for j,row in enumerate(d['frames']):
  t=row['t'];u=np.asarray(row['u'],dtype=float);exact=low*math.cos(k*math.pi*t)+eps*high*math.cos((N-1)*math.pi*t)
  assert abs(t-min(T,j*dt))<1e-12 and u[0]==u[-1]==0
  assert np.allclose(row['e'],exact,atol=1e-12,rtol=1e-12)
  err=rms(u[1:-1]-exact[1:-1]);errors.append(err)
  assert abs(err-row['rmse'])<1e-12*max(1,err)
  assert abs(np.max(abs(u))-row['max'])<1e-12*max(1,row['max'])
  if j:
   ref=prev[1:-1]+Courant**2/2*(L@prev[1:-1]) if j==1 else 2*prev[1:-1]-before[1:-1]+Courant**2*(L@prev[1:-1])
   assert np.max(abs(ref-u[1:-1]))<1e-12*max(1,np.max(abs(ref)))
  if Courant<=limit or eps>=.01:
   ref=low*modal(b1,j)+eps*high*modal(b2,j)
   diff=np.max(abs(u-ref))/max(1,np.max(abs(ref)));worst=max(worst,float(diff));assert diff<1e-9,(i,j,diff)
  before,prev=prev,u
 assert len(d['frames'])==steps+1
 if i<len(arc):
  r=arc[i]
  for key,v in [('C_actual',Courant),('dt',dt),('steps',steps),('C_limit',limit),('phase_ratio',d['ratio']),('final_rmse',errors[-1]),('max_rmse',max(errors)),('final_max_abs',d['frames'][-1]['max'])]:assert abs(float(r[key])-v)<1e-11*max(1,abs(v))
print('12 archived +10 boundary trajectories, independent tridiagonal spectrum and recurrence; modal cosine/cosh global reference when well-conditioned; max normalized global error',worst)
