import random,json,subprocess
from fractions import Fraction as F
from decimal import Decimal,localcontext,ROUND_HALF_UP
r=random.Random(96);Q=[]
for mode in ['absolute','delta']:
 for unit in ['K','C','F']:
  for s in ['0','-0.000000001','-273.15','-459.67','1','-1','1000000000','-1000000000','+0.125']+[f'{r.randint(-100000,100000)/100:.2f}' for i in range(60)]:Q.append([s,unit,mode])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{try{return M.convert(...x)}catch(e){return null}})))"],input=json.dumps(Q).encode()))
for (s,u,m),z in zip(Q,R):
 v=F(s);a=F(27315,100);b=F(32);c=(v-(b if m=='absolute' else 0))*F(5,9) if u=='F' else v-(a if m=='absolute' and u=='K' else 0);k=c+(a if m=='absolute' else 0);f=c*F(9,5)+(b if m=='absolute' else 0)
 if m=='absolute' and k<0:assert z is None;continue
 for key,x in zip(['K','C','F'],[k,c,f]):
  assert F(z[key]['exact'])==x
  with localcontext() as ctx:
   ctx.prec=60;d=(Decimal(x.numerator)/Decimal(x.denominator)).quantize(Decimal('0.000000001'),rounding=ROUND_HALF_UP)
   assert Decimal(z[key]['decimal'])==d
print('PASS',len(Q),'independent Fraction conversions & Decimal HALF_UP, limits, zero/sign, absolute vs intervals')
