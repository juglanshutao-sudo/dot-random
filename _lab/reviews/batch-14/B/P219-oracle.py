import json,math
from fractions import Fraction
rows=json.load(open('evidence/experiment.json'));assert len(rows)==504
symbols='0123456789abcdefghijklmnopqrstuvwxyz'
for r in rows:
 s,b=r['source'],r['base'];f=Fraction(s);n,d=abs(f.numerator),f.denominator
 assert r['n']==str(n) and r['d']==str(d)
 assert r['sign']==('-' if f<0 else '')
 whole=n//d;part=Fraction(n%d,d)
 assert int(r['whole'],b)==whole
 pref=int(r['prefix'],b);assert pref==math.floor(part*b**32)
 seq=r['seq'];l=len(seq)
 if r['kind']=='finite':
  assert Fraction(int(seq or '0',b),b**l)==part
 elif r['kind']=='repeating':
  k=r['repeatAt']; assert 0<=k<l
  x=int(seq[:k] or '0',b);y=int(seq[k:],b)
  assert Fraction(x,b**k)+Fraction(y,b**k*(b**(l-k)-1))==part
 else:
  assert r['kind']=='truncated' and l==64 and int(seq,b)==math.floor(part*b**64)
 # independent remainder cycle length via exact Fraction states
 states={};a=part;digits=[]
 while a and a not in states and len(digits)<64:
  states[a]=len(digits);a*=b;q=int(a);digits.append(symbols[q]);a-=q
 assert ''.join(digits)==seq
 assert r['kind']==('finite' if not a else 'repeating' if a in states else 'truncated')
 if a and a in states:assert r['repeatAt']==states[a]
 v=float(n)/float(d);whole_f=math.floor(v);a=v-whole_f;approx='';bad=False
 for _ in range(32):
  a*=b;q=math.floor(a)
  if not 0<=q<b:bad=True;break
  approx+=symbols[q];a-=q
 assert approx==r['approx'] and bad==r['bad']
 assert int(r['approxInt'],b)==whole_f
 # BigInt(Math.floor(Number)) preserves the actual binary64 integer exactly.
 assert r['integerMatch']==(r['whole']==r['approxInt'])
 m=next((i+1 for i in range(32) if i>=len(approx) or approx[i]!=r['prefix'][i]),None)
 assert m==r['firstMismatch']
print('PASS 504 rational values independently Fraction reconstruction / floor / cycle detection and Python binary64 iterative approximate digits')
import subprocess
tests=[(s,b) for s in ['1152921504606846976','1000000000000000000000','9007199254740993','999999999999999999999999999999/3'] for b in [2,3,8,10,16,36]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.compare(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(tests).encode()))
for (s,b),r in zip(tests,out):
 f=Fraction(s);n,d=abs(f.numerator),f.denominator
 assert int(r['approxInt'],b)==math.floor(float(n)/float(d))
 assert r['integerMatch']==(n//d==math.floor(float(n)/float(d)))
print('PASS 24 large integer regression cases verified actual binary64 integer in each radix')
