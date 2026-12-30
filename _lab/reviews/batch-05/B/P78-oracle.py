from collections import Counter
import json
from pathlib import Path
rows=json.loads(Path('evidence/experiment.json').read_text())
assert len(rows)==288
def rng(s):
 while True:
  s=(s*1664525+1013904223)%2**32;yield s/2**32
for row in rows:
 seed,typ,w,d,n=[row[k] for k in ['seed','type','width','depth','length']]
 gen=rng(seed)
 stream=[int(next(gen)*64) if typ=='uniform' else int(next(gen)**3*64) if typ=='skew' else i//30%16*4+int(next(gen)*4) for i in range(n)]
 counts=Counter(stream);ran=rng(seed+1000)
 par=[[1+int(next(ran)*256),int(next(ran)*257)] for _ in range(d)]
 assert row['params']==par
 actual=[counts[k] for k in range(128)]
 # For each row/bucket group key frequencies, independent from stream-update algorithm.
 bucket=lambda k,i: (par[i][0]*k+par[i][1])%257%w
 T=[[sum(actual[k] for k in range(128) if bucket(k,i)==b) for b in range(w)] for i in range(d)]
 assert T==row['table']
 errs=[]
 for k,r in enumerate(row['rows']):
  bs=[bucket(k,i)for i in range(d)]
  est=min(T[i][b]for i,b in enumerate(bs));e=est-actual[k];assert e>=0
  assert r==dict(key=k,actual=actual[k],estimate=est,error=e,buckets=bs)
  errs.append(e)
 assert row['mean']==sum(errs)/128 and row['max']==max(errs) and row['p95']==sorted(errs)[121] and row['positive']==sum(e>0 for e in errs)
print(len(rows),'full experiments,',len(rows)*128,'individual keys, exact independent weighted-bucket frequency grouping and summary; no underestimates')
