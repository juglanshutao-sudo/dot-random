import json,sys,math,csv,subprocess
from pathlib import Path
import mpmath as mp
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());mp.mp.dps=70
def check(r):
 q=mp.mpf(str(r['q']));N=r['N'];ratio=r['ratio'];a=float(mp.sin(mp.pi*q)/(mp.pi*q))if q else 1.
 if float(q).is_integer()and q:a=0.
 assert math.isclose(a,r['amp'],rel_tol=2e-14,abs_tol=1e-30) and r['exact']==r['amp']**2
 assert abs(r['angle']-math.degrees(math.asin(r['q']/ratio)))<1e-12
 for k in ['mid','trap']:
  # independent complex exponent long precision; midpoint/trapezoidal actual sample grid.
  u=np.arange(N if k=='mid'else N+1,dtype=np.longdouble)
  y=(u+(.5 if k=='mid'else 0))/N-.5
  f=np.exp(2j*np.longdouble(str(mp.pi))*np.longdouble(str(q))*y)
  if k=='trap':f[0]*=.5;f[-1]*=.5
  z=complex(f.sum()/N);x=r[k]
  assert abs(z-complex(x['re'],x['im']))<3e-13
  assert abs(x['I']-abs(z)**2)<5e-13 and abs(x['err']-abs(z-a))<3e-13
for r in rows:check(r)
for a,r in zip(csv.DictReader((p/'evidence/summary.csv').open()),rows):
 assert all(float(a[k])==r[k]for k in ['ratio','q','N'])
 assert float(a['analyticI'])==r['exact'] and float(a['midI'])==r['mid']['I'] and float(a['trapI'])==r['trap']['I']
 assert float(a['midAmpError'])==r['mid']['err'] and float(a['trapAmpError'])==r['trap']['err']
cases=[(ratio,q,N)for ratio,q in [(2,2),(2,-2),(200,-40),(200,39.99999999999999),(200,1.0000000000000002),(200,-1.0000000000000002),(200,.0000000000000001),(200,0),(200,4)]for N in [4,4096]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))",json.dumps(cases)],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'edge, independent 70digit sinc/complex longdouble field, intensity/error/CSV PASS')
