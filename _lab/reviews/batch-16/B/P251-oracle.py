import json,math
from fractions import Fraction
rows=json.load(open('evidence/experiment.json'));assert len(rows)==1200
def roundx(x,mode):
 lo=math.floor(x);hi=math.ceil(x)
 if mode=='floor':return lo
 if mode=='ceil':return hi
 dist=x-lo
 if dist<Fraction(1,2):return lo
 if dist>Fraction(1,2):return hi
 if mode=='positive':return hi
 if mode=='away':return lo if x<0 else hi
 return lo if lo%2==0 else hi
def fmt(n,p):
 digits=str(abs(n)).zfill(p+1);return ('-' if n<0 else '')+(digits if not p else digits[:-p]+'.'+digits[-p:])
for r in rows:
 s,p,mode=r['source'],r['p'],r['mode'];x=Fraction(s)*10**p
 exact=roundx(x,mode)
 binary=float(s)*10**p
 fp=roundx(Fraction.from_float(binary),mode)
 assert r['exactUnits']==str(exact) and r['approxUnits']==str(fp)
 assert r['differenceUnits']==str(fp-exact)
 assert r['exact']==fmt(exact,p) and r['approx']==fmt(fp,p)
 assert r['tie']==(x.denominator==2) and r['different']==(exact!=fp)
 assert float(r['scaledNumber'])==binary
print('PASS 1200 independent Fraction exact signed rounding + exact binary64 fraction, all modes/target units/difference')
