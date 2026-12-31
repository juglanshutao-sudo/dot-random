import sys,hashlib,json,subprocess,math,itertools
from pathlib import Path
import numpy as np
from scipy.special import ellipk
from scipy.integrate import solve_ivp,simpson
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def period(q):return 4/math.sqrt(1+q/2)*ellipk(-q/(2+q))
def approx(q,n):
 th=np.linspace(0,math.pi/2,n+1);return 4*simpson(1/np.sqrt(1+q*(1+np.sin(th)**2)/2),x=th)
def independent_event(q):
 def rhs(t,z):return [z[1],-z[0]-q*z[0]**3]
 def ev(t,z):return z[0]
 ev.direction=-1;ev.terminal=True
 s=solve_ivp(rhs,[0,20],[1,0],events=ev,rtol=1e-12,atol=1e-13,method='DOP853')
 return 4*s.t_events[0][0]
cases=[dict(q=q,n=n,dt=dt) for q,n,dt in itertools.product([-.95,-.87,-.42,0,.19,1.43,3],[16,70,512],[.005,.027,.1])]
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]));mx=0;mxt=0
for c,z in zip(cases,out):
 q,n,dt=c['q'],c['n'],c['dt'];P=period(q);a=approx(q,n);b=independent_event(q);assert abs(P-b)<1e-10
 assert abs(z['values'][0]-a)<1e-12 and abs(z['values'][2]-2*math.pi)<1e-12 and abs(z['values'][3]-2*math.pi*(1-3*q/8))<1e-12
 assert abs(z['rows'][0][1]-abs(approx(q,2*n)-a))<1e-12
 d=abs(z['values'][1]-P);mxt=max(mxt,d);assert d<.005
 assert abs(z['rows'][3][1]-(.5+q/4))<1e-12
 for i in range(81):
  Q=-.95+3.95*i/80;d=abs(z['series'][0][i]-approx(Q,n));mx=max(mx,d);assert d<1e-12
print(len(cases),'fresh Simpson values and all 81 chart points via scipy.simpson, elliptic integral exact period and independent DOP853 event, max chart diff',mx,'RK4 vs exact max',mxt)
import csv
archive=list(csv.DictReader((p/'evidence/reference.csv').open()))
for d in archive:
 q,n,dt=float(d['q']),int(d['N']),float(d['dt']);P=period(q);S=approx(q,n);R=independent_event(q)
 assert abs(P-float(d['scipy_ellipk_period']))<1e-11 and abs(R-float(d['scipy_event_period']))<1e-10 and abs(S-float(d['simpson']))<1e-11
 assert abs(abs(float(d['rk4'])-P)-float(d['rk4_error']))<1e-10 and abs(abs(S-P)-float(d['simpson_error']))<1e-10
 assert abs(float(d['perturbation'])-2*math.pi*(1-3*q/8))<1e-11
print(len(archive),'archive elliptic/event/Simpson/approximation errors; verified genuine negative perturbation counterexamples')
