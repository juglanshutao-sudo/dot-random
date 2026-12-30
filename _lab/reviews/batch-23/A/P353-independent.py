import sys,json,math,subprocess,gzip,hashlib,csv
from pathlib import Path
import numpy as np
import mpmath as mp
p=Path(sys.argv[1])
if (p/'evidence/experiment.json.gz').exists():
 raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());rows=json.loads(raw)
 for f in (p/'evidence').glob('*sha*'):assert hashlib.sha256(raw).hexdigest() in f.read_text()
else:rows=json.loads((p/'evidence/experiment.json').read_text())
mp.mp.dps=65;mx=0
def check(r):
 global mx
 L,x,d,I,N=[r[z]for z in ['L','x','r','I','N']]
 a,b,rr,ii=[mp.mpf(str(z))for z in [-L/2-x,L/2-x,d,I]]
 # direct high precision antiderivative; exact physical bounds formed in mp to avoid cancellation
 ell=mp.mpf(str(L));xx=mp.mpf(str(x));a=-ell/2-xx;b=ell/2-xx
 exact=float(mp.mpf('1e-7')*ii/rr*(b/mp.sqrt(b*b+rr*rr)-a/mp.sqrt(a*a+rr*rr)))
 assert math.isclose(exact,r['exact'],rel_tol=2e-12,abs_tol=1e-30)
 if exact:mx=max(mx,abs(exact-r['exact'])/abs(exact))
 z=np.arange(N+1,dtype=np.longdouble);spacing=np.longdouble(L)/N;left=-np.longdouble(L)/2-np.longdouble(x);dd=np.longdouble(d)
 f=lambda z:dd/((left+z*spacing)**2+dd**2)**np.longdouble(1.5)
 mid=float(np.longdouble(1e-7)*I*spacing*np.sum(f(z[:-1]+.5),dtype=np.longdouble))
 tr=f(z);trap=float(np.longdouble(1e-7)*I*spacing*(np.sum(tr[1:-1],dtype=np.longdouble)+(tr[0]+tr[-1])/2))
 for k,value in [('mid',mid),('trap',trap)]:
  assert math.isclose(value,r[k],rel_tol=2e-12,abs_tol=1e-30)
  e=abs(r[k]-r['exact']);assert e==r[k+'Error']
  assert r[k+'Rel'] is None if not exact else r[k+'Rel']==e/abs(r['exact'])
 assert abs(r['dx']-L/N)<1e-14
for r in rows:check(r)
assert len(rows)==180
for a,r in zip(csv.DictReader((p/'evidence/summary.csv').open()),rows):
 for k,v in a.items():assert float(v)==r[k]
cases=[(L,x,r,I,N)for L,x,r in [(.1,20,.01),(.1,-20,.01),(10,0,.01),(10,5,.01),(.1,0,10),(10,-20,10)]for I in [-10,0,1e-6]for N in [4,10000]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))",json.dumps(cases)],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'edge comparisons, 65digit antiderivative and longdouble quadrature/Csv, max relative exact',mx,'PASS')
