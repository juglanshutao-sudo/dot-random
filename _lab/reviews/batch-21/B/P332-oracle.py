import random,json,subprocess
from openpyxl.utils import get_column_letter
rng=random.Random(374);Q=[];expected=[]
def addr(c,r,ac=0,ar=0):return ('$' if ac else '')+get_column_letter(c)+('$' if ar else '')+str(r)
for i in range(340):
 s=(rng.randint(1,16384),rng.randint(1,1048576));d=(rng.randint(1,16384),rng.randint(1,1048576));dc,dr=d[0]-s[0],d[1]-s[1]
 if i%4==0:s=(1,1);d=(16384,1048576);dc,dr=d[0]-s[0],d[1]-s[1]
 def token():
  c,r=rng.randint(1,16384),rng.randint(1,1048576);ac,ar=rng.randrange(2),rng.randrange(2);old=addr(c,r,ac,ar)
  c+=0 if ac else dc;r+=0 if ar else dr
  return old,addr(c,r,ac,ar) if 1<=c<=16384 and 1<=r<=1048576 else '#REF!'
 pairs=[token() for j in range(8)]
 def f(k):
  t=[p[k] for p in pairs]
  return '=SUM('+t[0]+':'+t[1]+')+IF(TRUE,ROUND('+t[2]+'+1.25E-10,2),LOG10('+t[3]+'))&"A1 ""B3"""&'+t[4]+'+'+t[5]+'-'+t[6]+'^'+t[7]
 Q.append([f(0),addr(*s),addr(*d)]);expected.append((f(1),pairs,dc,dr))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.move(...x))))"],input=json.dumps(Q).encode()))
for x,(f,pairs,dc,dr) in zip(out,expected):
 assert x['out']==f and x['dc']==dc and x['dr']==dr and x['warning']==sum(b=='#REF!' for a,b in pairs)
 assert [(p['from'],p['to']) for p in x['changes']]==pairs
print('PASS 340 composed A1 formulas, 2720 actual independent openpyxl column addresses and mixed axes, exact string escaping/exponents/ranges/bounds')
