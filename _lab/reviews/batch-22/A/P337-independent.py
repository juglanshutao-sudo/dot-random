import json,sys,math,subprocess,csv,gzip,hashlib
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);raw=gzip.decompress((p/"evidence/experiment.json.gz").read_bytes()); rows=json.loads(raw); assert hashlib.sha256(raw).hexdigest() in (p/"evidence/raw-sha256.txt").read_text()
# dimensionless height z=h/h0, τ=t/T, dz/dτ=-2√z; normalized update independent of physical scale.
def check(r):
 h0=r['h0'];n=r['N'];ratio=r['ratio'];T=math.sqrt(2*h0/9.81)/ratio;d=1/n;z=1.;tr=[1.];event=None
 for j in range(2*n):
  root=math.sqrt(z)
  if r['m']=='Euler':
   if root<=2*d: event=j*d+root/2;z=0.
   else:z-=2*d*root
  else:
   if root<=d:event=j*d+root;z=0.
   else:
    z-=2*d*math.sqrt(max(0,z-d*root))
    if z<=0:event=j*d+root;z=0.
  tr.append(z)
  if event is not None:break
 assert abs(T-r['T'])<1e-11*max(1,T) and abs(r['dt']-T/n)<1e-11*max(1,T)
 # at exact event-boundary floating ties can shift the zero by one equivalent grid step; compare actual rows separately if needed.
 assert len(tr)==len(r['rows']),(r['h0'],ratio,n,r['m'],len(tr),len(r['rows']))
 for j,(a,b) in enumerate(zip(tr,r['rows'])):
  assert abs(b['t']/T-j/n)<2e-14
  assert abs(b['h']/h0-a)<1e-10 and abs(b['exact']/h0-max(0,1-j/n)**2)<1e-13
 err=max(abs(a-max(0,1-j/n)**2) for j,a in enumerate(tr));assert abs(r['maxError']/h0-err)<1e-10
 assert (event is None)==(r['event'] is None)
 if event is not None:
  assert abs(event-r['event']/T)<1e-9 and abs(event-1-r['relEvent'])<1e-9
for r in rows:check(r)
assert len(rows)==120
for a,r in zip(csv.DictReader((p/'evidence/summary.csv').open()),rows):
 for k,v in a.items():
  z=r[{'method':'m','analyticT':'T','max_error':'maxError','relative_event':'relEvent'}.get(k,k)]
  assert v==z if isinstance(z,str) else float(v)==z
extra=[(h,r,n,m)for h in [.01,.0123,10] for r in [.0001,.05] for n in [5,7,5000] for m in ['Euler','Midpoint']]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.run(...x))))",json.dumps(extra)],cwd=p))
for r in data:check(r)
print(len(rows),'raw +',len(data),'extreme independent dimensionless trajectories',sum(len(r['rows']) for r in rows+data),'states; analytic/event/error/CSV PASS')
