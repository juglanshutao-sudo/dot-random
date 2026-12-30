import numpy as np,random,json,subprocess,math
rng=random.Random(238);cases=[]
for _ in range(160):
 n=rng.randrange(1,18);s=rng.randrange(n);e=[[u,v,rng.randrange(-5,10)] for u in range(n) for v in range(n) if rng.random()<.12]
 cases.append([n,s,e])
# explicit unreachable negative loop, reachable loop, zero cycle
cases += [[4,0,[[0,1,2],[2,3,-4],[3,2,1]]],[4,0,[[0,1,1],[1,1,-1],[1,2,0]]],[3,0,[[0,1,0],[1,0,0],[1,2,1]]]]
js="const M=require('./model'); console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>{let r=M.solve(...x);r.dist=r.dist.map(v=>Number.isFinite(v)?v:v===Infinity?'INF':'NEG');return r})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (n,s,e),r in zip(cases,out):
 a=np.full((n,n),np.inf)
 np.fill_diagonal(a,0)
 for u,v,w in e:a[u,v]=min(a[u,v],w)
 for k in range(n):a=np.minimum(a,a[:,k,None]+a[None,k,:])
 d=[];neg=set();edge={(u,v):w for u,v,w in e}
 for j in range(n):
  if any(a[k,k]<0 and math.isfinite(a[s,k]) and math.isfinite(a[k,j]) for k in range(n)):d.append('NEG');neg.add(j)
  elif not math.isfinite(a[s,j]):d.append('INF')
  else:d.append(int(a[s,j]))
 assert d==r['dist'] and set(r['neg'])==neg
 for j,v in enumerate(d):
  p=r['paths'][j]
  if isinstance(v,str):assert p is None
  else:assert p[0]==s and p[-1]==j and sum(edge[u,v] for u,v in zip(p,p[1:]))==d[j]
print('PASS 163 independent Floyd closure graphs with reachable vs unreachable negative cycles, path cost and reachability')
