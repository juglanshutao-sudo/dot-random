import json, csv, cmath, math
import numpy as np
from scipy.integrate import quad
from pathlib import Path
p=Path(__file__).resolve().parent/'evidence'
data=json.loads((p/'experiment.json').read_text())
out=[]
for a in data:
 mode,tau,w,N,burn=[a[k] for k in ['mode','tau','w','N','burn']]
 comps=[(6,1)] if mode==1 else [(3,1),(3,tau)]
 # independent quadrature of exponential impulse response over 60 time constants
 H=2+sum(d*complex(quad(lambda u:math.exp(-u)*math.cos(w*t*u),0,60,epsabs=1e-11,limit=500)[0],-quad(lambda u:math.exp(-u)*math.sin(w*t*u),0,60,epsabs=1e-11,limit=500)[0]) for d,t in comps)
 assert abs(H-complex(a['exact']['re'],-a['exact']['loss']))<1e-9
 # closed complex geometric series of exact held-midpoint convolution
 ang=2*math.pi/N;h=ang/w
 sample=[]
 for i in range(N):
  k=burn*N+i
  val=2*math.cos(i*ang)
  for d,t in comps:
   decay=math.exp(-h/t);ratio=decay*cmath.exp(-1j*ang)
   v=d*(1-decay)*cmath.exp(1j*(k-.5)*ang)*(1-ratio**k)/(1-ratio)
   val+=v.real
  sample.append(val)
 diff=max(abs(v-r[1]) for v,r in zip(sample,a['samples']))
 assert diff<1e-10,diff
 projected=2/N*sum(v*cmath.exp(-1j*i*ang) for i,v in enumerate(sample))
 assert abs(projected-complex(a['re'],-a['loss']))<1e-10
 err=abs(projected-H);out.append([mode,tau,w,N,err,diff,H.real,-H.imag])
with (p/'reference.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['mode','tau2','omega','N','complex_error','sample_oracle_error','quad_real','quad_loss']);w.writerows(out)
print('PASS',len(out),'independent convolution/finite geometric-series comparisons; max error by N',[(n,max(r[4] for r in out if r[3]==n)) for n in [16,64,256]],'max sample diff',max(r[5] for r in out))
