from fractions import Fraction
import random,json,subprocess,math,itertools
rng=random.Random(464)
fractions=[(a,b)for a in range(-12,13)for b in range(-10,11)if b]
fractions += [(rng.randrange(-10**60+1,10**60),rng.randrange(1,10**60)*rng.choice([-1,1]))for i in range(60)]
f=[1,1]
while len(str(f[-1]))<60:f.append(f[-1]+f[-2])
fractions += [(f[-1],f[-2]),(-f[-1],f[-2]),(0,-1),(10**60-1,-1),(1,10**60-1),(-1,10**60-1)]
terms=[[0],[1,1],[-1,1],[-2,3,1,1],[1]*100,[-1]+[1]*100,[0]+[3]*90,[0,10**60-1]]
for i in range(80):terms.append([rng.randint(-10,10)]+[rng.randint(1,10)for j in range(rng.randrange(1,30))])
def reconstruct(a):
 v=Fraction(a[-1])
 for x in a[-2::-1]:v=x+1/v
 return v
code="""const m=require('./model.js');let x=JSON.parse(require('fs').readFileSync(0,'utf8'));function go(c){try{let [k,a]=c;return k==='a'?m.analyze(...a.map(BigInt)):m.reconstruct(a.map(BigInt))}catch(e){return {error:e.message}}}console.log(JSON.stringify(x.map(go),(k,v)=>typeof v==='bigint'?v.toString():v))"""
inputs=[['a',[str(a),str(b)]]for a,b in fractions]+[['r',list(map(str,a))]for a in terms]+[['a',['1','0']],['a',['1'+'0'*60,'1']],['r',[]],['r',['1','0']],['r',['1','-2']],['r',['1']*301],['r',['9'*60]*4]]
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(inputs).encode()))
for (a,b),r in zip(fractions,out):
 F=Fraction(a,b);assert (int(r['n']),int(r['d']))==(F.numerator,F.denominator)
 N,D=F.numerator,F.denominator;aa=[];last=None
 for i,row in enumerate(r['rows']):
  q,rem=divmod(N,D);aa.append(q)
  assert row['i']==i and [int(row[k])for k in ('a','dividend','divisor','rem')]==[q,N,D,rem]
  C=reconstruct(aa);P,Q=C.numerator,C.denominator
  assert (int(row['p']),int(row['q']))==(P,Q)
  error=F-C;assert (int(row['errN']),int(row['errD']))==(error.numerator,error.denominator)
  if last:assert P*last.denominator-last.numerator*Q==(-1)**(i-1)
  last=C;N,D=D,rem
 assert not D and last==F and (len(aa)==1 or aa[-1]>1)
for a,r in zip(terms,out[len(fractions):]):
 v=reconstruct(a);assert tuple(map(int,r))==(v.numerator,v.denominator)
for r in out[len(fractions)+len(terms):]:assert 'error' in r,r
print('PASS',len(fractions),'independent exact signed fraction expansions with Python floor divmod / nested Fraction / reduced signed errors / adjacent determinant; 88 reverse constructions and 7 rejected cases')
