import json,gzip,hashlib,math
from fractions import Fraction
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read());assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment.sha256').read().split()[0]
rows=json.loads(raw);assert len(rows)==135
for r in rows:
 s=r['seed'];a=[]
 for i in range(r['n']):
  s=(1664525*s+1013904223)%2**32;a.append(r['offset']+r['scale']*(2*s/2**32-1))
 if r['order']!='raw':a.sort(reverse=r['order']=='desc')
 assert a==[float(x) for x in r['data']]
 n=len(a);xs=[Fraction.from_float(x) for x in a];mean=sum(xs)/n
 variance=sum((x-mean)**2 for x in xs)/n
 f=r['fraction'];assert variance==Fraction(int(f['num']),int(f['den']))
 v=float(variance);assert float(r['exact'])==v
 total=sq=m=m2=0.
 for i,x in enumerate(a,1):
  total+=x;sq+=x*x;d=x-m;m+=d/i;m2+=d*(x-m)
 vals={'naive':sq/n-(total/n)**2,'welford':m2/n}
 for key,x in vals.items():
  assert float(r[key])==x
  err=abs(x-r['exact'])
  assert float(r[key+'Abs'])==err
  if v:assert r[key+'Rel']==err/r['exact']
  else:assert r[key+'Rel'] is None
print('PASS 135 original generated streams 17280 samples independent exact Fraction central variance, naive/Welford binary64 reproductions and errors')
import subprocess,random
rng=random.Random(285)
cases=[[0,5e-324],[0,1e-162],[0,3e-162],[0,1e-161],[1e-160,-1e-160,0],[1e12,1e12,0],[1e12,5e-324,-1e12],[0,0],[2**-537,-2**-537],[2**-538,-2**-538]]
for _ in range(60):
 e=rng.randrange(-600,-480);cases.append([math.ldexp(rng.randrange(-1000,1001),e) for j in range(rng.randrange(1,12))])
js="""const M=require('./model');let x=JSON.parse(require('fs').readFileSync(0,'utf8'));let tiny=M.generate(1,5.27864054311067e-10,1e-9,'raw',0);console.log(JSON.stringify([tiny,M.solve(tiny),x.map(M.solve)]))"""
tiny,tr,out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert tr['exact']==0 and tr['fraction']==dict(num='0',den='1');cases.append(tiny);out.append(tr)
for a,r in zip(cases,out):
 xs=[Fraction.from_float(x) for x in a];n=len(xs);m=sum(xs)/n;exact=sum((x-m)**2 for x in xs)/n
 assert Fraction(int(r['fraction']['num']),int(r['fraction']['den']))==exact
 assert float(r['exact'])==float(exact),(a,r,float(exact))
print('PASS 71 independent tiny/cancel/subnormal/extreme exact rounding cases including root legal generated tiny n1')
