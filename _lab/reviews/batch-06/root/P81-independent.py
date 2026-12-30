from pathlib import Path
import math,csv,sys
p=Path(sys.argv[1])
rows=list(csv.DictReader((p/'evidence/experiment.csv').open()))
assert len(rows)==20 and len(set((r['N'],r['r']) for r in rows))==20
err=0
for row in rows:
 N=int(row['N']);r=float(row['r']);T=float(row['T']);dt=r/N**2
 # Diagonalize the tridiagonal update with the discrete sine basis.
 # Apply the last fractional step to each of the two excited modes.
 steps=math.ceil(T/dt-1e-12);full=steps-1;last=T-full*dt
 exact_s=[];numeric_s=[]
 for k,amp in [(1,1),(N-1,1e-6)]:
  eig=-4*N*N*math.sin(k*math.pi/(2*N))**2
  exact_s.append(amp*math.exp(-(k*math.pi)**2*T))
  numeric_s.append(amp*(1+dt*eig)**full*(1+last*eig))
 vec=[sum(a*math.sin(k*math.pi*j/N) for a,k in zip(numeric_s,[1,N-1])) for j in range(1,N)]
 ref=[sum(a*math.sin(k*math.pi*j/N) for a,k in zip(exact_s,[1,N-1])) for j in range(1,N)]
 values={'dt':dt,'finite_limit':1/(2*math.cos(math.pi/(2*N))**2),'max_amplification':max(abs(1-4*r*math.sin(k*math.pi/(2*N))**2) for k in range(1,N)), 'rmse':math.hypot(*(a-b for a,b in zip(vec,ref)))/math.sqrt(N-1),'max_abs':max(map(abs,vec))}
 assert int(row['steps']) in (steps,steps+1)
 for k,v in values.items():
  actual=float(row[k]);relative=abs(v-actual)/max(1,abs(v));err=max(err,relative);assert math.isclose(actual,v,rel_tol=2e-7,abs_tol=1e-10),(row,k,v,actual)
print('20 fixed rows independent discrete sine eigenmode solution; normalized maximum discrepancy',err)
