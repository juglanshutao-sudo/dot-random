from pathlib import Path
import json,math,mpmath as mp,random,subprocess,collections
mp.mp.dps=70
D=json.loads(Path('evidence/experiment.json').read_text());R=D['data'];assert len(R)==28
maxerr=0
def verify(r):
 global maxerr
 a,z,s=map(lambda x:mp.mpf(str(x)),[r['r'],r['z'],r['sigma']]);eps=mp.mpf('8.8541878128e-12');q=z/a
 exact=1-q/mp.sqrt(1+q*q)
 # Independent Coulomb ring integral in normalized radius t=r'/R.
 integ=mp.quad(lambda t:q*t/(t*t+q*q)**mp.mpf('1.5'),[0,q,1]if q<1 else [0,1])
 assert abs(integ-exact)/exact<mp.mpf('1e-50')
 E0=s*mp.mpf('1e-9')/(2*eps);Q=mp.pi*(a/100)**2*s*mp.mpf('1e-9');point=Q/(4*mp.pi*eps*(z/100)**2)
 checks={'q':q,'exact':exact,'plane':1,'point':mp.mpf('.5')/q**2,'ep':abs(1/exact-1),'ec':abs(point/(E0*exact)-1),'E0':E0,'Q':Q,'Ex':E0*exact,'Ep':E0,'Epoint':point}
 for k,v in checks.items():
  err=abs(r[k]-float(v))/(max(abs(float(v)),1e-15));maxerr=max(maxerr,err)
  assert err<2e-6 if k in ('ep','ec') else err<1e-12,(k,r[k],float(v),err)
 return checks
for r in R:verify(r)
summary=D['summary'];assert summary['cases']==28
assert summary['planeWithin5pct']==sum(r['ep']<=.05 for r in R) and summary['pointWithin5pct']==sum(r['ec']<=.05 for r in R)
assert summary['planeBetter']==sum(r['ep']<r['ec']for r in R) and summary['pointBetter']==sum(r['ec']<r['ep']for r in R) and summary['ties']==sum(r['ep']==r['ec']for r in R)
rng=random.Random(481);cs=[[10**rng.uniform(-1,2),10**rng.uniform(-3,3),rng.uniform(1,1000)]for _ in range(42)]
cs += [[.1,1000,1],[100,.001,1000],[1,1,1],[10,10,10]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.solve(...a))))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for r in out:verify(r)
print('PASS 28 archive +46 independently supplied disk parameters, 70-digit ring quadrature and direct exact formula, Coulomb point field, SI conversion, relative errors and summary; max relative delta',maxerr)
