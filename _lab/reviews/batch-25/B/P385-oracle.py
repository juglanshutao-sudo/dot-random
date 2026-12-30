from pathlib import Path
import json,gzip,mpmath as mp
mp.mp.dps=60
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==126
delta=0;states={}
for d in R:
 r,a,b,u=map(lambda k:mp.mpf(str(d[k])),['R','n1','n2','u'])
 theta=mp.asin(u);normal=-theta
 q=a*u/b;ci=mp.cos(theta);x=r*(1-ci);y=r*u
 if q>1:state='TIR';angle=mp.pi-2*theta
 elif a==b:state='straight';angle=0
 else:state='critical' if q==1 else 'transmitted';angle=normal+mp.asin(q)
 assert d['state']==state;states[state]=states.get(state,0)+1
 dx,dy=mp.cos(angle),mp.sin(angle)
 for key,v in [('x',x),('y',y),('dx',dx),('dy',dy),('ci',ci),('q',q)]:
  assert abs(d[key]-v)<1e-12
 if state in ['TIR','straight']:assert d['focus'] is None and d['rel'] is None
 else:
  f=x-y*dx/dy;par=r*b/(b-a);rel=(f-par)/abs(par)
  for key,v in [('focus',f),('paraxial',par)]:
   de=abs(d[key]-v)/max(abs(v),1);delta=max(delta,float(de));assert de<1e-11
  assert abs(d['rel']-rel)<1e-11
 assert abs(d['dx']**2+d['dy']**2-1)<1e-12
print('PASS 126 independent high precision Snell angular geometry, ray axis focus, near-equal indices and critical states',states,'max relative delta',delta)
