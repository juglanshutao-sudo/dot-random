import sys,json,subprocess,random
from pathlib import Path
p=Path(sys.argv[1]);arc=json.loads((p/'evidence/experiment.json').read_text());assert len(arc)==360
def generate(seed,n,k):
 def text(n):
  nonlocal seed
  b=''
  for _ in range(n):seed=(1664525*seed+1013904223)%2**32;b+='abcd'[seed*4//2**32]
  return b
 a=text(n);b=text(n) if k=='far' else a[:-4] if k=='gap' else a[:n//2]+'z'+a[n//2+1:]
 return a,b
# Independent full Levenshtein row recurrence by columns, not banded implementation.
def distance(a,b):
 row=list(range(len(b)+1))
 for i,x in enumerate(a,1):
  new=[i]
  for j,y in enumerate(b,1):new.append(min(row[j]+1,new[-1]+1,row[j-1]+(x!=y)))
  row=new
 return row[-1]
def count(n,m,k):
 if abs(n-m)>k:return 0
 return sum(max(0,min(m,i+k)-max(0,i-k)+1) for i in range(n+1))
for r in arc:
 a,b=generate(r['seed'],r['n'],r['type']);assert (a,b)==(r['a'],r['b'])
 d=distance(a,b);assert r['full']==d and r['band']==(d if d<=r['k'] else None) and r['fullCells']==(len(a)+1)*(len(b)+1) and r['bandCells']==count(len(a),len(b),r['k'])
for k in [0,2,8]:
 rows=[r for r in arc if r['k']==k];print(k,len(rows),sum(r['band'] is not None for r in rows),sum(r['fullCells'] for r in rows),sum(r['bandCells'] for r in rows))
r=random.Random(199);cases=[['','',0],['','abc',2],['','abc',3],['🐱a🐱','🐱🐱',1],['é','e\u0301',2],['a'*500,'a'*499,1],['a'*500,'b'*500,500],['x'*500,'',500]]
for _ in range(100):cases.append([''.join(r.choices('aβ😀中',k=r.randrange(40))),''.join(r.choices('aβ😀中',k=r.randrange(40))),r.randrange(41)])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(([x,y,k])=>[m.full(x,y),m.band(x,y,k)])))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for (a,b,k),(f,d) in zip(cases,out):
 ref=distance(a,b);assert f['distance']==ref and d['distance']==(ref if ref<=k else None)
 assert f['cells']==(len(a)+1)*(len(b)+1) and d['cells']==count(len(a),len(b),k)
 # Every computed cell whose full distance is within threshold must retain same value.
 for i,row in enumerate(d['matrix']):
  for j,v in enumerate(row):
   if abs(len(a)-len(b))>k or abs(i-j)>k:assert v is None
   elif f['matrix'][i][j]<=k:assert v==f['matrix'][i][j]
print('360 archived threshold workloads +108 extra Unicode/max/empty/length-gap; exact complete distances, threshold outcomes, evaluated cell count and band membership')
