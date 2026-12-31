from pathlib import Path
import sys,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
def oracle(n,q,k):
 a=list(range(n));trace=[]
 for v in q:
  i=a.index(v);s=i if k=='front' else min(1,i) if k=='transpose' else 0
  if k=='front':a=[v]+a[:i]+a[i+1:]
  elif k=='transpose' and i:a=a[:i-1]+[v,a[i-1]]+a[i+1:]
  trace.append(dict(v=v,c=i+1,s=s,order=a[:]))
 return dict(comparisons=sum(z['c'] for z in trace),swaps=sum(z['s'] for z in trace),trace=trace)
r=random.Random(680);cases=[(1,[0]*600),(64,list(range(64))*4),(64,[63]*600),(64,[63]*200+[0]*200), (8,[7,6]*200)]
for _ in range(100):
 n=r.randint(1,64);cases.append((n,[r.randrange(n) for _ in range(r.randint(1,150))]))
js="""let m=require(process.argv[1]);let q=JSON.parse(process.argv[2]);console.log(JSON.stringify(q.map(([n,x])=>['fixed','front','transpose'].map(k=>m.solve(n,x,k)))))"""
for i in range(0,len(cases),15):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve()),json.dumps(cases[i:i+15])]))
 for (n,q),v in zip(cases[i:i+15],out):
  assert v==[oracle(n,q,k) for k in ['fixed','front','transpose']]
print('105 fresh lists including max queries, pure list slices exact permutation trace, comparisons+adjacent swap counts')
raw=(p/'evidence/experiment.json').read_bytes();assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0]
D=json.loads(raw);assert len(D)==96;seed=90771
def rng():
 global seed
 seed=(seed*1664525+1013904223)&0xffffffff;return seed>>8
for e in D:
 n,kind=e['n'],e['kind'];q=[]
 for i in range(240):
  q.append(i%n if kind=='rotation' else (n-1 if rng()%10<8 else rng()%n) if kind=='hot' else ((n-1 if i<120 else 0) if rng()%10<8 else rng()%n) if kind=='phase' else rng()%n)
 assert q==e['q']
 for k,v in zip(['fixed','front','transpose'],e['metrics']):
  x=oracle(n,q,k);assert v==[x['comparisons'],x['swaps']]
 if kind=='rotation':assert e['metrics'][1][0]>=e['metrics'][0][0]
print('96 archived sequences, 23040 original requests regenerated and 69120 strategy transitions checked; rotation counterexample retained')
