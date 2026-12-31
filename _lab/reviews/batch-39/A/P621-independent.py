from common import *
from collections import Counter
def ref(a,k):
 # Explicit residual token bag: when k+1 distinct exist, delete one occurrence of each.
 residual=[];D=0;peak=0
 for x in a:
  residual.append(x);s=set(residual)
  if len(s)>k:
   assert len(s)==k+1;D+=1
   for q in s:residual.remove(q)
  peak=max(peak,len(set(residual)))
 rem=Counter(residual);exact=Counter(a);ver={x:exact[x] for x in rem};heavy=sorted(x for x,c in exact.items() if c*(k+1)>len(a))
 miss=sorted(set(exact)-set(rem));err=max(exact[x]-rem[x] for x in exact)
 assert len(a)==len(residual)+(k+1)*D and all(0<=exact[x]-rem[x]<=D for x in exact) and set(heavy)<=set(rem)
 return dict(counters=dict(rem),verified=ver,exact=dict(exact),rounds=D,decrements=k*D,peak=peak,heavy=heavy,miss=miss,err=err)
def check(a,k,r):
 e=ref(a,k)
 for x in ('counters','verified','exact'):assert dict(r[x])==e[x]
 for x in ('rounds','decrements','peak','heavy','err'):assert r[x]==e[x]
 assert sorted(r['miss'])==e['miss']
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='bf4243136fbbf6e47d63c255261fbe0f927755fc35caa15ad691e8b951662cab'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==162
 for r in raw:check(r['a'],r['k'],r)
 rng=random.Random(621);cases=[[[0,1,2,0,1,2],2],[[99]*300,1],[list(range(100))*3,12],[[0],12]]
 for _ in range(100):
  n=rng.randrange(1,301);a=[rng.randrange(100) for _ in range(n)];cases.append([a,rng.randrange(1,13)])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(([a,k])=>{let r=M.solve(a,k);return {...r,counters:[...r.counters],verified:[...r.verified],exact:[...r.exact]}})))')
 for (a,k),r in zip(cases,got):check(a,k,r)
 print('PASS 162 archive +104 new,',sum(len(r['a']) for r in raw)+sum(len(a) for a,k in cases),'tokens explicit residual cancellation, exact frequencies/strict heavies/mass/error bound')
