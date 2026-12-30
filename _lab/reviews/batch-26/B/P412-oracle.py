import random,json,subprocess
from decimal import Decimal,ROUND_HALF_UP,localcontext
r=random.Random(67);L=['en-US','de-DE','fr-FR','hi-IN','ar-EG','ja-JP','zh-CN'];Q=[]
for locale in L:
 for v in ['-0','1.005','-1.125','1000','1000000000','-999999999.999999','1234567.89']:
  for group in [False,True]:Q.append([v,locale,group,2,2])
 for i in range(72):
  a=r.randrange(-999999999,1000000000);v=f'{a}.{r.randrange(1000000):06d}';m=r.randrange(7);n=r.randrange(m,7);Q.append([v,locale,bool(r.randrange(2)),m,n])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.format(...x))))"],input=json.dumps(Q).encode()))
for (s,l,group,m,n),z in zip(Q,R):
 d=Decimal(str(float(s)));q=d.copy_abs().quantize(Decimal(1).scaleb(-n),rounding=ROUND_HALF_UP);v=f'{q:f}'
 a,_,frac=v.partition('.')
 while len(frac)>m and frac.endswith('0'):frac=frac[:-1]
 frac=frac.ljust(m,'0')
 sep={'de-DE':'.','fr-FR':'\u202f','ar-EG':'\u066c'}.get(l,',')
 dec={'de-DE':',','fr-FR':',','ar-EG':'\u066b'}.get(l,'.')
 digits=z['resolved']['numberingSystem'];parts=z['parts'];assert ''.join(v['value'] for v in parts)==z['formatted']
 if group:
  groups=[];length=3
  while len(a)>length:
   groups.insert(0,a[-length:]);a=a[:-length];length=2 if l=='hi-IN' else 3
  groups.insert(0,a);a=sep.join(groups)
 expected=a+(dec+frac if frac else '')
 if digits=='arab':expected=expected.translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
 elif digits=='latn' and l=='ar-EG':expected=expected.replace('\u066c',',').replace('\u066b','.')
 if d.is_signed():expected=('-' if l!='ar-EG' else '\u061c-')+expected
 assert expected==z['formatted'],(s,l,m,n,z['formatted'],expected)
print('PASS',len(Q),'independent Decimal half-expand exact symbols, 7 locale grouping/parts, signed zero and max domain, ICU numbering')
