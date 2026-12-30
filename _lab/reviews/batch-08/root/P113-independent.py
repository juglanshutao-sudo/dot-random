from pathlib import Path
import math,csv,sys
p=Path(sys.argv[1]);rows=list(csv.DictReader((p/'evidence/experiment.csv').open()));assert len(rows)==12
worst=0
for row in rows:
 N=int(row['N']);requested=float(row['C_requested']);T=4;eps=1e-8;k=2
 steps=math.ceil(T*N/requested-1e-12);dt=T/steps;C=dt*N
 def mode(m,i):
  beta=1-2*(C*math.sin(m*math.pi/(2*N)))**2
  if abs(beta)<=1:return math.cos(i*math.acos(beta))
  return (-1 if i%2 else 1)*math.cosh(i*math.acosh(-beta))
 x=[i/N for i in range(1,N)]
 rms=[];maxabs=[]
 for i in range(steps+1):
  vals=[mode(k,i)*math.sin(k*math.pi*t)+eps*mode(N-1,i)*math.sin((N-1)*math.pi*t) for t in x]
  exact=[math.cos(k*math.pi*i*dt)*math.sin(k*math.pi*t)+eps*math.cos((N-1)*math.pi*i*dt)*math.sin((N-1)*math.pi*t) for t in x]
  rms.append(math.hypot(*(a-b for a,b in zip(vals,exact)))/math.sqrt(N-1));maxabs.append(max(map(abs,vals)))
 d={'C_actual':C,'dt':dt,'steps':steps,'C_limit':1/math.cos(math.pi/(2*N)),'phase_ratio':2*math.asin(C*math.sin(k*math.pi/(2*N)))/(dt*k*math.pi),'final_rmse':rms[-1],'max_rmse':max(rms),'final_max_abs':maxabs[-1]}
 for key,value in d.items():
  actual=float(row[key]);e=abs(actual-value)/max(1,abs(value));worst=max(worst,e);assert math.isclose(actual,value,rel_tol=2e-6,abs_tol=1e-8),(row,key,value,actual,e)
print('12 fixed wave trajectories independently diagonalized: Chebyshev cosine/cosh mode solution; max normalized difference',worst)
