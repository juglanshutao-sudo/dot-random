import math,json,random,subprocess
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text());assert len(rows)==120
def check(inputs,e,s):
 a,b=map(lambda x:abs(int(x)),inputs);g=math.gcd(a,b)
 assert int(e['gcd'])==int(s['gcd'])==g
 ee=[];x,y=a,b
 while y:
  q,r=divmod(x,y);ee.append(dict(op='mod',a=str(x),b=str(y),r=str(r)));x,y=y,r
 assert e['trace']==ee and e['counts']==dict(mod=len(ee))
 # independent count using trailing bit extraction and batched divide; reconstruct each emitted intermediate.
 T=[];factor=1
 def add(op,x,y,factor):T.append(dict(op=op,a=str(x),b=str(y),factor=str(factor)))
 if a and b:
  ctz=lambda x:(x&-x).bit_length()-1
  common=min(ctz(a),ctz(b))
  for i in range(common):
   a//=2;add('shift',a,b,factor)
   b//=2;factor*=2;add('shift',a,b,factor)
  for _ in range(ctz(a)):a//=2;add('shift',a,b,factor)
  while b:
   for _ in range(ctz(b)):b//=2;add('shift',a,b,factor)
   a,b=min(a,b),abs(a-b);add('subtract',a,b,factor)
  if factor>1:a*=factor;add('restore',a,b,factor)
 assert T==s['trace'] and s['counts']=={k:sum(r['op']==k for r in T)for k in ['shift','subtract','restore']}
for r in rows:check(r['input'],r['euclid'],r['stein'])
rng=random.Random(15);cases=[['0','0'],['0','-4'],['-4','0'],['+8','-12'],[str(2**800),str(2**770)]]+[[str(rng.randrange(-10**100,10**100)),str(rng.randrange(-10**100,10**100))]for _ in range(80)]
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>[M.euclid(...x),M.stein(...x)])))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for x,(e,s)in zip(cases,o):check(x,e,s)
print(len(rows),'raw experiments and',len(cases),'negative/zero/large cases Python math.gcd with exact Euclid remainder and Stein shift/subtract/restore traces')
