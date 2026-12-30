import math,csv,sys
from pathlib import Path
p=Path(sys.argv[1]);rows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(rows)==27
worst=0
for row in rows:
 a=float(row['angle_deg'])*math.pi/180;dt=float(row['dt']);T=float(row['T']);m=row['method']
 t=0.;q=a;v=0.;E0=1-math.cos(q);errors=[0.]
 j=0
 def f(q,v):return (v,-math.sin(q))
 while t<T:
  j+=1;nxt=min(j*dt,T);h=nxt-t
  assert h>0
  if m=='euler':q,v=q+h*v,v-h*math.sin(q)
  elif m=='semi':v=v-h*math.sin(q);q=q+h*v
  else:
   # Independent Butcher tableau implementation.
   k=[]
   A=[[],[.5],[0,.5],[0,0,1]]
   for ar in A:
    zq=q+h*sum(aa*z[0] for aa,z in zip(ar,k))
    zv=v+h*sum(aa*z[1] for aa,z in zip(ar,k))
    k.append(f(zq,zv))
   b=[1/6,1/3,1/3,1/6]
   q+=h*sum(bi*z[0] for bi,z in zip(b,k));v+=h*sum(bi*z[1] for bi,z in zip(b,k))
  t=nxt
  errors.append(.5*v*v+1-math.cos(q)-E0)
 assert j==int(row['steps'])
 vals={'E0':E0,'max_abs_dE':max(map(abs,errors)),'rms_dE':math.hypot(*errors)/math.sqrt(len(errors)),'final_dE':errors[-1],'relative_max':max(map(abs,errors))/E0,'final_q':q}
 for k,val in vals.items():
  actual=float(row[k]);err=abs(actual-val)/max(1,abs(val));worst=max(worst,err);assert err<3e-8,(row,k,actual,val,err)
print('27 independent discrete Hamiltonian trajectories and energy metrics, normalized max difference',worst)
for m in ['euler','semi','rk4']:
 print(m,'max abs energy range',min(float(r['max_abs_dE']) for r in rows if r['method']==m),max(float(r['max_abs_dE']) for r in rows if r['method']==m))
