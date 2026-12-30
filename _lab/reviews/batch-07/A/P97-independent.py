import sys,json,math,subprocess,csv,itertools
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
p=Path(sys.argv[1]);arc=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(arc)==27
keys=['euler','semi','rk4'];cases=[dict(angle=a,dt=h,T=80) for a,h in itertools.product([5,45,140],[.02,.05,.1])]+[dict(angle=a,dt=h,T=T) for a,h,T in [(0,.005,.02),(0,.2,100),(170,.2,100),(170,.005,100),(1,.1,.023),(45,.1,.3),(45,.05,.081)]]
# Independently implement vector stage method using Butcher tableau and kick-drift splitting.
A=np.array([[0,0,0,0],[.5,0,0,0],[0,.5,0,0],[0,0,1,0]]);B=np.array([1,2,2,1])/6
def field(y):return np.array([y[1],-math.sin(y[0])])
def step(y,h,m):
 if m=='euler':return y+h*field(y)
 if m=='semi':
  v=y[1]-h*math.sin(y[0]);return np.array([y[0]+h*v,v])
 ks=np.zeros((4,2))
 for i in range(4):ks[i]=field(y+h*(A[i]@ks))
 return y+h*(B@ks)
def energy(y):return .5*y[1]**2+2*math.sin(y[0]/2)**2
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.run(x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
worst=0
for i,(c,d) in enumerate(zip(cases,out)):
 q0=c['angle']*math.pi/180;y0=np.array([q0,0.]);E0=energy(y0);assert abs(d['E0']-E0)<1e-13
 for m in keys:
  s=d['series'][m];t0=0.;y=y0.copy();dE=[]
  for j,row in enumerate(s):
   t=row['t']
   if j:
    h=t-t0;assert h>0 and h<=c['dt']+1e-12
    # independently compare one step with actual previous y, avoid long-trajectory chaos sensitivity
    prev=s[j-1];local=step(np.array([prev['q'],prev['w']]),h,m)
    assert np.max(abs(local-np.array([row['q'],row['w']])))<=2e-12*max(1,abs(row['q']),abs(row['w']))
    y=step(y,h,m)
   v=np.array([row['q'],row['w']]);E=energy(v);de=E-E0;dE.append(de)
   assert abs(row['E']-E)<1e-11*max(1,E) and abs(row['delta']-de)<1e-11*max(1,E)
   assert row['rel'] is None if E0==0 else abs(row['rel']-de/E0)<1e-11*max(1,abs(de/E0))
   # Global independent trajectory is numerically comparable for these deterministic cases except possible chaotic large drift.
   norm=np.max(abs(v-y))/max(1,np.max(abs(v)));worst=max(worst,norm)
   assert norm<1e-7,(i,m,j,norm)
   t0=t
  assert t0==c['T'];a=np.array(dE);st=d['stats'][m]
  for k,v in [('maxAbs',max(abs(a))),('rms',np.sqrt(np.mean(a*a))),('final',a[-1])]:assert abs(st[k]-v)<1e-10*max(1,abs(v))
  if i<9:
   ar=next(x for x in arc if float(x['angle_deg'])==c['angle'] and float(x['dt'])==c['dt'] and x['method']==m)
   for k,v in [('steps',len(s)-1),('E0',E0),('max_abs_dE',st['maxAbs']),('rms_dE',st['rms']),('final_dE',st['final']),('relative_max',st['relative']),('final_q',s[-1]['q'])]:assert abs(float(ar[k])-v)<1e-10*max(1,abs(v))
 # High precision adaptive physical solution to validate RK4 convergence over short integration.
 if c['T']<.5 and c['angle']>0:
  sol=solve_ivp(lambda t,y:field(y),(0,c['T']),y0,rtol=1e-12,atol=1e-14)
  s=d['series']['rk4'][-1];assert np.max(abs(sol.y[:,-1]-[s['q'],s['w']]))<2e-5
print('27 archived method trajectories +',len(cases[9:])*3,'extra boundary trajectories; independent Butcher matrix, kick-drift, energy/step/local recurrence and archive verified, max global normalized error',worst)
