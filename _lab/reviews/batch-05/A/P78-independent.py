import sys,json,subprocess,random
from pathlib import Path
from collections import Counter
import numpy as np
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==288
def rolls(seed,n):
 a=seed
 for _ in range(n):
  a=(1664525*a+1013904223)%2**32;yield a/2**32
def generate(n,s,k):
 u=np.array(list(rolls(s,n)))
 if k=='uniform':return (u*64).astype(int)
 if k=='skew':return (u**3*64).astype(int)
 return (np.arange(n)//30%16*4+(u*4).astype(int))
def oracle(data,w,d,s):
 h=list(rolls(s,d*2));params=[(1+int(h[2*i]*256),int(h[2*i+1]*257)) for i in range(d)]
 a=np.bincount(data,minlength=128);keys=np.arange(128)
 buckets=np.asarray([((x*keys+y)%257)%w for x,y in params])
 tab=np.asarray([np.bincount(row,weights=a,minlength=w).astype(int) for row in buckets])
 estimates=np.min(tab[np.arange(d)[:,None],buckets],axis=0)
 errors=estimates-a;assert min(errors)>=0
 results=[dict(key=i,actual=int(a[i]),estimate=int(estimates[i]),error=int(errors[i]),buckets=buckets[:,i].tolist()) for i in keys]
 return dict(table=tab.tolist(),params=[list(x) for x in params],rows=results,mean=float(errors.mean()),p95=int(sorted(errors)[121]),max=int(max(errors)),positive=int(sum(errors>0)))
def check(expected,actual):
 assert all(expected[k]==actual[k] for k in expected)
for row in rows:
 data=generate(row['length'],row['seed'],row['type'])
 check(oracle(data,row['width'],row['depth'],row['seed']+1000),row)
r=random.Random(411);cases=[]
for w,d in [(1,1),(1,8),(128,1),(128,8),(17,5)]:
 for s in (0,2**32-1):
  for data in [[],[127]*30000,[0,127,0], [r.randrange(128) for _ in range(3000)]]:
   cases.append([data,w,d,s])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>m.analyze(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'model.js').resolve())],input=json.dumps(cases).encode()))
for case,result in zip(cases,out):check(oracle(np.array(case[0],dtype=int),*case[1:]),result)
for w in [8,32,64]:
 for d in [1,4]:
  a=[x for x in rows if x['width']==w and x['depth']==d]
  print(w,d,len(a),np.mean([x['mean'] for x in a]),max(x['max'] for x in a))
print('288 archived +',len(cases),'additional all counters, frequency estimates, per-key errors exactly match')
