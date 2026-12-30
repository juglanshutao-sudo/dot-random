import sys,json,math,csv,subprocess
from pathlib import Path
import mpmath as mp
from fractions import Fraction as F
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());mp.mp.dps=80
maxRel=0
def check(r):
 global maxRel
 R,n1,n2,u=[mp.mpf(str(r[k]))for k in ['R','n1','n2','u']]
 a=mp.asin(u);q=n1*u/n2;ci=mp.cos(a);x=R*(1-ci);y=R*u
 cmp=F(str(r['n2']))-F(str(r['n1']))*F(str(r['u']))
 assert math.isclose(r['x'],float(x),rel_tol=2e-12,abs_tol=1e-20) and math.isclose(r['y'],float(y),rel_tol=1e-14)
 para=None if n1==n2 else R*n2/(n2-n1)
 if cmp<0:
  assert r['state']=='TIR' and r['focus'] is None
  dx,dy=-mp.cos(2*a),mp.sin(2*a)
 elif n1==n2:
  assert r['state']=='straight' and r['focus'] is None and r['paraxial'] is None
  dx,dy=mp.mpf(1),mp.mpf(0)
 else:
  b=mp.pi/2 if cmp==0 else mp.asin(q);theta=b-a;dx,dy=mp.cos(theta),mp.sin(theta);focus=x-y*dx/dy
  assert r['state']==('critical' if cmp==0 else 'transmitted')
  assert math.isclose(r['focus'],float(focus),rel_tol=5e-12,abs_tol=1e-12)
  maxRel=max(maxRel,abs(r['focus']-float(focus))/max(abs(float(focus)),1e-20))
  assert abs(r['rel']-float((focus-para)/abs(para)))<2e-12
 if para is not None:assert math.isclose(r['paraxial'],float(para),rel_tol=2e-13)
 for k,z in [('dx',dx),('dy',dy)]:assert math.isclose(r[k],float(z),rel_tol=5e-12,abs_tol=1e-14)
 assert abs(math.hypot(r['dx'],r['dy'])-1)<1e-13
for r in rows:check(r)
assert len(rows)==126
for a,r in zip(csv.DictReader((p/'evidence/summary.csv').open()),rows):
 for k,v in a.items():
  z=r['rel'if k=='relative'else k]
  assert v==z if isinstance(z,str) else (v=='' if z is None else float(v)==z)
cases=[(R,n1,n2,u)for R in [.1,100]for n1,n2 in [(2,1),(1,2),(1.5,1.5000000000000002),(1.5000000000000002,1.5),(3,1.5),(1,1)]for u in [.001,.49999999999999994,.5,.5000000000000001,.95]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))",json.dumps(cases)],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'edge; independent 80-digit angular Snell and exact decimal critical/TIR; max focus relative',maxRel,'PASS')
