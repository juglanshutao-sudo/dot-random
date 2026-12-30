import json,subprocess
from pathlib import Path
p=Path(__file__).parent
raw=json.loads((p/'evidence/experiment.json').read_text())
assert len(raw)==192
code="""const J=require('./model.js'),fs=require('fs');const rows=JSON.parse(fs.readFileSync(0,'utf8'));for(let r of rows){let a=J.compare(r.a,r.b);console.log(JSON.stringify([a.hash.pairs,a.merge.pairs,a.hash.lookups,a.merge.sortComparisons,a.merge.scanComparisons]))}"""
answers=subprocess.check_output(['node','-e',code],input=json.dumps(raw),text=True,cwd=p).splitlines()
for row,line in zip(raw,answers):
 a,b=row['a'],row['b'];state=row['seed'];kind=row['kind'];n=row['n']
 for i in range(n):
  state=(1664525*state+1013904223)%2**32;x=state/2**32
  state=(1664525*state+1013904223)%2**32;y=state/2**32
  assert a[i]==(i if kind=='unique' else 0 if kind=='skew' and x<.8 else int(x*32))
  assert b[i]==(n-1-i if kind=='unique' else 100+int(y*32) if kind=='disjoint' else 0 if kind=='skew' and y<.8 else int(y*32))
 h,m,gets,sort,scan=json.loads(line)
 oracle=sorted([i,j] for i,x in enumerate(a) for j,y in enumerate(b) if x==y)
 assert sorted(h)==sorted(m)==oracle and len(oracle)==row['count']
 assert gets==len(a)+len(b)==row['hash']['lookups'] and sort==row['merge']['sortComparisons'] and scan==row['merge']['scanComparisons']
 assert row['hash']['bucketCount']==len(set(b))
print('PASS 192 pairs independently generated input, exhaustive quadratic pair multiset exact, row counts and instrumentation consistency')
