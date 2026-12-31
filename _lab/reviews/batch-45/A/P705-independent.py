import sys,json,subprocess,hashlib
from pathlib import Path
from decimal import Decimal, localcontext
import mpmath as mp
p=Path(sys.argv[1]); print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
cases=[dict(r=r,theta=t) for r in [1.1,1.12,1.7,3.17,15,127.3,10100,999999.9,1000000] for t in [0,12.31,37.4,78,89.999,89.999999,90,90.000001,90.001,126.62,179.99,180]]
out=json.loads(subprocess.check_output(['node','-e',"const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))",str((p/'model.js').resolve()),json.dumps(cases)]))
mp.mp.dps=70
maxrel=0
for c,a in zip(cases,out):
 r,t=mp.mpf(str(c['r'])),mp.mpf(str(c['theta']))
 if t==90: v=f=mp.mpf(0)
 else:
  z=r*mp.cos(t*mp.pi/180); y=r*mp.sin(t*mp.pi/180)
  v=1/mp.sqrt((z-1)**2+y*y)-1/mp.sqrt((z+1)**2+y*y)
  f=2*mp.cos(t*mp.pi/180)/r**2
  rel=abs((mp.mpf(a['values'][0])-v)/v); maxrel=max(maxrel,float(rel)); assert rel<2e-6,(c,rel)
 assert abs(a['values'][1]-f)<max(mp.mpf('1e-24'),abs(f)*mp.mpf('2e-6'))
 if t==90: assert a['values'][0]==0 and a['values'][1]==0 and a['values'][2] is None
 else: assert abs(a['values'][2]-abs((f-v)/v))<2e-12
print(len(cases),'high precision Cartesian charge/cancellation checks; max relative exact error',maxrel)
import csv
a=list(csv.DictReader((p/'evidence/reference.csv').open()));m=0
for d in a:
 r,t=mp.mpf(float(d['r'])),mp.mpf(float(d['theta']))
 if t==90:v=mp.mpf(0)
 else:
  z=r*mp.cos(t*mp.pi/180);y=r*mp.sin(t*mp.pi/180);v=1/mp.sqrt((z-1)**2+y*y)-1/mp.sqrt((z+1)**2+y*y)
 assert abs(mp.mpf(d['ref70digit'])-v)<max(mp.mpf('1e-25'),abs(v)*mp.mpf('2e-14')),(d,v)
 m=max(m,float(abs(mp.mpf(d['stable'])-v)))
print(len(a),'archived high precision references verified; max stable absolute error',m)
