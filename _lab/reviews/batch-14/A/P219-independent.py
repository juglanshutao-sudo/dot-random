import sys,json,subprocess,math
from pathlib import Path
from fractions import Fraction
p=Path(sys.argv[1]).resolve();digits='0123456789abcdefghijklmnopqrstuvwxyz'
def encode(x,b):
 if x==0:return '0'
 out=[]
 while x:x,k=divmod(x,b);out.append(digits[k])
 return ''.join(out[::-1])
def verify(r):
 B=r['base'];v=Fraction(r['source']);q=abs(v);a,d=q.numerator,q.denominator;sg='-' if v<0 else ''
 assert r['n']==str(a) and r['d']==str(d) and r['sign']==sg
 whole,rem=divmod(a,d);assert r['whole']==encode(whole,B)
 seq=r['seq'];N=len(seq);v0=int(seq or '0',B);cut=r['repeatAt'];tot=Fraction(whole)+Fraction(v0,B**N)
 if r['kind']=='finite':
  assert tot==q and cut==-1 and (not seq or seq[-1]!='0')
  notation=sg+encode(whole,B)+('.'+seq if seq else '')
 elif r['kind']=='repeating':
  assert 0<=cut<N
  pref=seq[:cut];period=seq[cut:];L=N-cut
  tot=Fraction(whole)+Fraction(int(pref or '0',B),B**cut)+Fraction(int(period,B),B**cut*(B**L-1))
  assert tot==q
  # prove first repeated remainder (no earlier repeat): modular values by powers
  remainders=[(rem*pow(B,i,d))%d for i in range(N+1)];assert len(set(remainders[:-1]))==N and remainders[-1]==remainders[cut]
  notation=sg+encode(whole,B)+'.'+pref+'('+period+')'
 else:
  assert r['kind']=='truncated' and N==64 and cut==-1 and tot<=q<tot+Fraction(1,B**64)
  remainders=[(rem*pow(B,i,d))%d for i in range(65)];assert len(set(remainders))==65 and 0 not in remainders
  notation=sg+encode(whole,B)+'.'+seq+'…'
 assert r['notation']==notation
 assert len(r['prefix'])==32 and int(r['prefix'],B)==(rem*B**32)//d
 x=float(a)/float(d);i=math.floor(x);f=x-i;seq2=''
 for _ in range(32):
  f*=B;k=math.floor(f)
  if k<0 or k>=B:break
  seq2+=digits[k];f-=k
 assert r['approxInt']==encode(i,B),(r['source'],B,r['approxInt'],encode(i,B))
 assert r['integerMatch']==(i==whole) and r['approx']==seq2 and r['bad']==(len(seq2)<32)
 mismatch=next((k+1 for k in range(32) if r['prefix'][k:k+1]!=seq2[k:k+1]),None);assert r['firstMismatch']==mismatch
archive=json.loads((p/'evidence/experiment.json').read_text());assert len(archive)==504
for r in archive:verify(r)
cases=[[s,b] for s in ['-0','+0.00','-0.1','-1/97','1/1','0/123','1000000000000000000000','1152921504606846976','9007199254740992','9007199254740993','999999999999999999999999999999','1/999999999999999999999999999999','999999999999999999999999999999.999999999999999999999999999999'] for b in [2,3,10,16,36]]
js="const R=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>R.compare(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
for r in out:verify(r)
print('504 original +',len(cases),'boundaries: Fraction inverse notation, modular cycle minimality/64-prefix interval, true IEEE integer and 32 float fractional digits all exact')
