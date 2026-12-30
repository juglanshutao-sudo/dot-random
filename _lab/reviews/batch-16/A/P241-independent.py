import sys,json,csv,subprocess,math
from pathlib import Path
import mpmath as mp
p=Path(sys.argv[1]).resolve();mp.mp.dps=80
def verify(row):
 E,eps,q=[row[k] for k in ['env','eps','q']]
 physical=mp.mpf('5.670374419e-8')*mp.mpf(eps)*mp.mpf(E)**4;scale=mp.mpf(row['scale']);assert abs(scale-physical)<abs(physical)*1e-14
 Q=mp.mpf(q);F=mp.mpf(E);h=4*scale/F;delta_linear=Q/h
 status='impossible' if Q< -scale else 'zeroK' if Q==-scale else 'valid';assert row['status']==status
 reference=dict(u=Q/scale,h=h,linearDelta=delta_linear,linear=F+delta_linear)
 if status!='impossible':
  T=F*mp.root(1+Q/scale,4);delta=T-F;error=abs(delta_linear-delta)
  reference.update(T=T,delta=delta,error=error,relativeDeltaError=error/abs(delta) if delta else None)
 else:reference.update(T=None,delta=None,error=None,relativeDeltaError=None)
 mx=0
 for k,z in reference.items():
  if z is None:assert row[k] is None
  else:
   actual=mp.mpf(row[k]);err=abs(actual-z)/max(abs(z),mp.mpf('1e-100'));mx=max(mx,float(err))
   # cancellation in displayed linear/absolute T near zero is tolerated by absolute K epsilon.
   assert abs(actual-z)<max(abs(z)*mp.mpf('5e-13'),mp.mpf('1e-10') if k=='linear' else mp.mpf('1e-100')),(k,E,eps,q,actual,z,err)
 return mx
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==108
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==108
cases=[]
for E in [50,2000]:
 for eps in [.01,1]:
  s=5.670374419e-8*eps*E**4
  for q in [-1e7,1e7,0,1e-20,-1e-20,-s,math.nextafter(-s,math.inf),math.nextafter(-s,-math.inf)]:cases.append([E,eps,q])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.solve(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
mx=0
for row in archive+out:mx=max(mx,verify(row))
for row,q in zip(rows,archive):
 for k,v in row.items():
  if q[k] is None:assert v==''
  elif k=='status':assert v==q[k]
  else:assert float(v)==float(q[k])
print('108 archive +',len(cases),'boundary, 80 digit quartic physics/tiny difference & impossible/zeroK; max relative discrepancy',mx,'full CSV exact')
