from pathlib import Path
import json,random,subprocess
R=json.loads(Path('evidence/experiment.json').read_text());assert len(R)==45
def verify(r):
 n,m=int(r['n']),int(r['m']);bits=bin(n)[2:]if n else ''
 assert r['bits']==bits
 F=[0,1%m]
 for i in range(n):F.append((F[-2]+F[-1])%m)
 expected=(F[n],F[n+1])
 for k in ('doubling','matrix','linear'):assert (int(r[k]['value']),int(r[k]['next']))==expected
 assert (r['linear']['add'],r['linear']['mul'])==(n,0)
 j=0;ones=0
 for i,(b,d,a) in enumerate(zip(bits,r['doubling']['trace'],r['matrix']['trace']),1):
  j=2*j+int(b);ones+=int(b)
  assert d['bit']==a['bit']==b and int(d['prefix'])==int(a['prefix'])==j
  assert [int(d['f']),int(d['g'])]==[F[j],F[j+1]]
  assert list(map(int,a['mat']))==[F[j+1],F[j],F[j],F[j-1]]
  assert [d['add'],d['mul']]==[3*i+ones,3*i]
  assert [a['add'],a['mul']]==[4*(i+ones),8*(i+ones)]
 assert len(r['doubling']['trace'])==len(r['matrix']['trace'])==len(bits)
 assert [r['doubling']['add'],r['doubling']['mul']]==[3*len(bits)+ones,3*len(bits)]
 assert [r['matrix']['add'],r['matrix']['mul']]==[4*(len(bits)+ones),8*(len(bits)+ones)]
for r in R:verify(r)
rng=random.Random(509);cs=[[str(rng.randrange(100001)),str(rng.randrange(1,10**59))]for i in range(35)]+[['100000','1'],['0','9'*60],['100000','9'*60],['1','2'],['2','2']]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(([n,m1])=>m.run(BigInt(n),BigInt(m1))),(k,v)=>typeof v==='bigint'?v.toString():v))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for r in out:verify(r)
print('PASS 45 archived +40 new modular Fibonacci cases, independent recurrence all prefix values and matrix identities, exact bit/count operations and max n/60-digit modulus including modulus1')
