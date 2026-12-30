import csv,math,json,subprocess
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
rows=list(csv.DictReader(Path('evidence/experiment.csv').open()))
assert len(rows)==27
methods=['euler','semi','rk4']
def integrate(angle,dt,T,kind):
 # Array-valued tableau stage formula (independent of hand-unrolled scalar code).
 def f(y):return np.array([y[1],-math.sin(y[0])])
 start=np.radians(angle);Y=np.array([start,0.]);out=[Y.copy()]
 times=np.minimum(np.arange(0,math.ceil(T/dt)+1)*dt,T);times[-1]=T
 A=np.array([[0,0,0,0],[.5,0,0,0],[0,.5,0,0],[0,0,1,0]])
 B=np.array([1,2,2,1])/6
 for h in np.diff(times):
  if h<=0:break
  if kind=='euler':Y=Y+h*f(Y)
  elif kind=='semi':
   Y=Y+np.array([0.,h*f(Y)[1]]);Y[0]+=h*Y[1]
  else:
   K=np.zeros((4,2))
   for i in range(4):K[i]=f(Y+h*A[i]@K)
   Y=Y+h*B@K
  out.append(Y.copy())
 out=np.array(out)
 E=.5*out[:,1]**2+2*np.sin(out[:,0]/2)**2;d=E-E[0]
 return out,[len(out)-1,E[0],max(abs(d)),np.sqrt(np.mean(d*d)),d[-1],max(abs(d))/E[0]if E[0]else None,out[-1,0]]
maxerr=0
for r in rows:
 angle,dt,T=map(float,[r['angle_deg'],r['dt'],r['T']]);kind=r['method']
 out,expected=integrate(angle,dt,T,kind)
 for k,v in zip(['steps','E0','max_abs_dE','rms_dE','final_dE','relative_max','final_q'],expected):
  e=abs(float(r[k])-v);maxerr=max(e,maxerr);assert e<5e-7*max(1,abs(v)),(r,k,v,e)
print(len(rows),'all raw experiments independent tableau and symplectic/Euler; max abs error',maxerr)
# Real continuous integration high-accuracy DOP853 reference on shorter, nonchaotic interval (not claimed as exact phase).
for angle in [5,45,140,170]:
 y0=[math.radians(angle),0]
 ref=solve_ivp(lambda t,y:[y[1],-math.sin(y[0])],[0,10],y0,rtol=1e-12,atol=1e-13,method='DOP853').y[:,-1]
 coarse,_=integrate(angle,.1,10,'rk4');fine,_=integrate(angle,.05,10,'rk4')
 assert np.linalg.norm(fine[-1]-ref)<np.linalg.norm(coarse[-1]-ref)
print('RK4 phase-state error decreases on halving step for four angles against DOP853 reference; limit no equality of phase and energy error')
