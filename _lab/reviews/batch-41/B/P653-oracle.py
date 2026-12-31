import random,json,gzip,hashlib,subprocess
from collections import Counter
MASK=2**32-1
def positions(x,k,m,s):
 H=[]
 for j in range(k):
  h=(((x+1)*0x9e3779b1)^((j+1)*0x85ebca6b)^s)&MASK
  h=((h^(h>>16))*0x7feb352d)&MASK
  h=((h^(h>>15))*0x846ca68b)&MASK
  H.append((h^(h>>16))%m)
 return H
def ref(ops,m,k,s):
 freq=Counter();ever=set()
 for x,d in ops:
  freq[x]+=d;assert freq[x]>=0
  if d>0:ever.add(x)
 P=[positions(i,k,m,s)for i in range(32)]
 # Independent aggregate-first net multiset projection with repeated positions.
 b=[sum(freq[i]*P[i].count(j)for i in range(32))for j in range(m)]
 o=[int(any(j in P[i]for i in ever))for j in range(m)]
 rows=[dict(x=i,truth=freq[i],count=min(b[j]for j in p),ordinary=all(o[j]for j in p))for i,p in enumerate(P)]
 absent=[r for r in rows if not r['truth']]
 assert all(r['count']>=r['truth'] for r in rows)
 return dict(b=b,o=o,rows=rows,absent=len(absent),fp=sum(r['count']>0 for r in absent),old=sum(r['ordinary']for r in absent))
if __name__=='__main__':
 from pathlib import Path
 q=Path('evidence/experiment.json');q=q if q.exists()else q.with_suffix('.json.gz')
 raw=q.read_bytes()if q.suffix!='.gz'else gzip.open(q,'rb').read()
 rows=json.loads(raw);assert len(rows)==216
 for r in rows:
  z=ref(r['ops'],r['m'],r['k'],r['seed']);assert all(v==r[h]for h,v in z.items()if h in r)
 rng=random.Random(653);cases=[]
 for _ in range(80):
  ops=[];live=Counter()
  for _ in range(rng.randrange(301)):
   x=rng.randrange(32);d=-1 if live[x]>0 and rng.random()<.45 else 1;ops.append([x,d]);live[x]+=d
  cases.append([ops,rng.randrange(2,129),rng.randrange(1,8),rng.randrange(2**32)])
 cases += [[[[0,1],[0,-1]],2,7,2**32-1],[[],2,7,0]]
 js="const M=require('./model'); console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,out):assert ref(*a)==r
 print('PASS 216 archived and 82 fresh valid signed updates, independent aggregate net multiset/repeated bucket locations and ordinary monotone bits, all queries/error counts')
