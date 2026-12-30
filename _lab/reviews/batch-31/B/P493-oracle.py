from pathlib import Path
import json,gzip,collections,math,random,subprocess
p=Path('evidence/experiment.json');R=json.loads(p.read_text()if p.exists()else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==72
def verify(a,z,traces=False):
 n=len(a);ref=sorted(enumerate(a),key=lambda e:(e[1],e[0]));fmt=lambda r:[(v['id'],v['key'])for v in r]
 assert fmt(z['radix']['records'])==fmt(z['merge']['records'])==ref
 if 'ref'in z:assert fmt(z['ref'])==ref
 if 'input'in z:assert fmt(z['input'])==list(enumerate(a))
 rv=z['radix'];assert [rv[k]for k in ('reads','writes','bucketIterations','countIncrements','scatterIncrements','comparisons')]==[8*n,4*n,1024,4*n,4*n,0]
 if traces:
  for p,t in enumerate(rv['trace']):
   mask=(1<<(8*(p+1)))-1
   # Stable low-prefix ordering independent of iterative counting-sort code.
   expected=sorted(enumerate(a),key=lambda e:((e[1]+2**31)&mask,e[0]))
   assert t['pass']==p+1 and fmt(t['records'])==expected
   c=collections.Counter(((v+2**31)>>(8*p))&255 for v in a)
   assert t['histogram']==[c[i]for i in range(256)]
 total=0;steps=0;w=1
 while w<n:
  comp=0;expected=[]
  for i in range(0,n,2*w):
   part=sorted(enumerate(a[i:i+2*w],i),key=lambda e:(e[1],e[0]))
   L=[j for j,x in enumerate(part)if x[0]<i+w];R=[j for j,x in enumerate(part)if x[0]>=i+w]
   comp+=min(max(L)+1,max(R)+1)if L and R else 0
   expected+=part
  total+=comp
  if traces:
   row=z['merge']['trace'][steps];assert row['width']==2*w and fmt(row['records'])==expected
  w*=2;steps+=1
 assert z['merge']['comparisons']==total and z['merge']['writes']==n*steps and z['merge']['reads']==n*steps+total
 for p in [z['radix'],z['merge']]:assert len(p['records'])==n
for r in R:
 n,mode,s=(r[k]for k in ('n','mode','seed'));a=[]
 for i in range(n):
  s=(1664525*s+1013904223)%2**32
  a.append(s*9//2**32-4 if mode=='duplicates'else (s-2**32 if s>=2**31 else s))
 if mode in ('sorted','reverse'):a.sort(reverse=mode=='reverse')
 assert a==r['a'];verify(a,r)
rng=random.Random(493);cs=[[rng.randint(-2**31,2**31-1)for i in range(rng.randrange(0,80))]for j in range(60)]
cs += [[],[1],[-2**31,2**31-1,0,-1,0,-2**31],[0]*2048,[2**31-1]*2048,list(range(2047,-1,-1)),[rng.randint(-9,9)for _ in range(2048)]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.run(a))))"
O=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for a,r in zip(cs,O):verify(a,r,True)
print('PASS 72 regenerated corpus and 67 additional stress arrays, independent stable order, all radix low-prefix/histogram stages and merge sorted blocks/last exhausted-side comparison counts; reads/writes/bucket scopes')
