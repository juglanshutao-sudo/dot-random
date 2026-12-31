import json,random,gzip,subprocess
from collections import Counter
MASK=2**32-1
def pos(x,j,w,s):
 h=(((x+1)*0x9e3779b1)^((j+1)*0x85ebca6b)^s)&MASK;h=((h^(h>>16))*0x7feb352d)&MASK;h=((h^(h>>15))*0x846ca68b)&MASK;return (h^(h>>16))%w
def ref(ops,w,d,s):
 P=[[pos(x,j,w,s)for j in range(d)]for x in range(32)];f=Counter();c=[[0]*w for _ in range(d)];writes=0
 for x,n in ops:
  f[x]+=n;v=[c[j][p]for j,p in enumerate(P[x])];target=min(v)+n
  # strictly positive weighted increment via raise-to-level; standard accumulate separately at end.
  for j,p in enumerate(P[x]):
   if c[j][p]<target:writes+=1;c[j][p]=target
 a=[[sum(f[x]for x in range(32)if P[x][j]==h)for h in range(w)]for j in range(d)]
 rows=[dict(x=x,truth=f[x],standard=min(a[j][p]for j,p in enumerate(P[x])),conservative=min(c[j][p]for j,p in enumerate(P[x])))for x in range(32)]
 assert all(r['truth']<=r['conservative']<=r['standard']for r in rows)
 assert all(c[j][h]<=a[j][h]for j in range(d)for h in range(w))
 return dict(a=a,c=c,rows=rows,standardMAE=sum(r['standard']-r['truth']for r in rows)/32,conservativeMAE=sum(r['conservative']-r['truth']for r in rows)/32,writes=writes,standardWrites=len(ops)*d)
if __name__=='__main__':
 from pathlib import Path
 q=Path('evidence/experiment.json');rows=json.load(open(q))if q.exists()else json.loads(gzip.open(q.with_suffix('.json.gz'),'rb').read());assert len(rows)==144
 for r in rows:
  ex=ref(r['ops'],r['w'],r['d'],r['seed']);assert all(ex[k]==r[k]for k in ['standardMAE','conservativeMAE','writes','standardWrites'])
 rng=random.Random(669);cases=[]
 for _ in range(83):cases.append([[[rng.randrange(32),rng.randrange(1,101)]for i in range(rng.randrange(301))],rng.randrange(2,129),rng.randrange(1,8),rng.randrange(2**32)])
 cases += [[[],2,7,0],[[[0,100],[31,100],[0,1]],2,7,2**32-1]]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,out):assert ref(*a)==r
 print('PASS 144 archived +85 fresh weighted insertion streams; unsigned hash, aggregate-net standard sketch, independent conservative threshold counter updates and all overestimation bounds, queries/writes')
