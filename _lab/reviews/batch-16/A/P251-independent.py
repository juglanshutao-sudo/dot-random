import sys,json,subprocess,math,itertools,decimal
from fractions import Fraction
from pathlib import Path
p=Path(sys.argv[1]).resolve();decimal.getcontext().prec=100
modes=['away','even','positive','floor','ceil']
def nearest(x,mode):
 # exact rational decision, including Math.round half toward positive infinity.
 q,r=divmod(x.numerator,x.denominator)
 if mode=='floor':return q
 if mode=='ceil':return q+int(r!=0)
 if 2*r<x.denominator:return q
 if 2*r>x.denominator:return q+1
 if mode=='positive':return q+1
 if mode=='away':return q+int(x>=0)
 return q+q%2
def fmt(n,p):
 s=str(abs(n)).zfill(p+1);return ('-' if n<0 else '')+(s[:-p]+'.'+s[-p:] if p else s)
def verify(r):
 s,p,mode=r['source'],r['p'],r['mode'];v=Fraction(s)*10**p;exact=nearest(v,mode);f=float(s)*float(10**p);approx=nearest(Fraction.from_float(f),mode)
 # The approximate JS integer output is rounded to binary64 first (not arbitrary int).
 approx=int(float(approx))
 assert r['exactUnits']==str(exact) and r['approxUnits']==str(approx) and r['differenceUnits']==str(approx-exact)
 assert r['exact']==fmt(exact,p) and r['approx']==fmt(approx,p) and r['different']==(exact!=approx)
 assert r['tie']==(v.denominator==2) and float(r['scaledNumber'])==f
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==1200
for r in archive:verify(r)
cases=[[s,p,m] for s,p,m in itertools.product(['-0','-0.000','0.49999999999999994','-0.49999999999999994','0.5000000000000001','-2.5','2.5','2.675','1.005','999999999999999999999999999999.999999999999999999999999999999','-999999999999999999999999999999','9007199254740992','9007199254740993','0.000000000050000000000000000001'],[0,2,10],modes)]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.compare(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for r in out:verify(r)
print('1200 archived +',len(cases),'boundaries; independent rational signed-floor/tie logic & exact IEEE float integer display, signs/units/precision all match')
