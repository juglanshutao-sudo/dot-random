from common import *
from collections import Counter
MOD=2**32
def h(x,j,m,s):
 u=(((x+1)*0x9e3779b1)%MOD)^(((j+1)*0x85ebca6b)%MOD)^s
 u=((u^(u>>16))*0x7feb352d)%MOD;u=((u^(u>>15))*0x846ca68b)%MOD;return ((u^(u>>16))%MOD)%m
def ref(ops,m,k,s):
 f=Counter();ever=set()
 for x,d in ops:
  f[x]+=d
  if f[x]<0:raise ValueError('invalid delete')
  if d>0:ever.add(x)
 maps=[Counter(h(x,j,m,s) for j in range(k)) for x in range(32)]
 # Independently reconstruct buckets from final truth with hash multiplicities; ordinary bit from ever-seen labels.
 B=[sum(f[x]*maps[x][i] for x in range(32)) for i in range(m)];O=[int(any(i in maps[x] for x in ever)) for i in range(m)]
 rows=[dict(x=x,truth=f[x],count=min(B[i] for i in maps[x]),ordinary=all(O[i] for i in maps[x])) for x in range(32)]
 absent=[r for r in rows if r['truth']==0];assert all(r['count']>=r['truth'] for r in rows) and all(r['ordinary'] for r in rows if r['truth']>0)
 return dict(b=B,o=O,rows=rows,absent=len(absent),fp=sum(r['count']>0 for r in absent),old=sum(r['ordinary'] for r in absent))
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='bad6676986af34a8f961c8976837aa04936c0e471fdd0407210a8178b238eaef'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==216
 for r in raw:
  e=ref(r['ops'],r['m'],r['k'],r['seed']);assert all(r[k]==e[k] for k in ['b','o','absent','fp','old'])
 rng=random.Random(653);cases=[[[],2,7,4294967295],[[[0,1],[0,1],[0,-1],[31,1],[31,-1]],2,7,0]]
 for _ in range(60):
  f=Counter();ops=[]
  for i in range(rng.randrange(301)):
   x=rng.randrange(32);d=rng.choice([-1,1]) if f[x] else 1;f[x]+=d;ops.append([x,d])
  cases.append([ops,rng.randrange(2,129),rng.randrange(1,8),rng.randrange(MOD)])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>M.solve(...x))))')
 for args,r in zip(cases,got):assert ref(*args)==r
 bad=[[[-1,1]],[[0,-1]],[[0,1],[0,-1],[0,-1]],[[32,1]]]
 assert all(candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(bad)+'.map(a=>{try{M.solve(a,8,3,0);return false}catch(e){return true}})))'))
 print('PASS 216 archive+62 new signed multiset streams, independent Python uint32 and final multiplicity reconstruction, all buckets/rows/false positives, illegal deletes')
