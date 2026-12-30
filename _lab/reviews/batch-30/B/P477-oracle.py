from pathlib import Path
import json,gzip,itertools,functools,collections,random,subprocess
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==108
def verify(n,E,r):
 edges=sorted(set(tuple(sorted(e))for e in E));assert list(map(tuple,r['edges']))==edges
 adj={u:set()for u in range(1,n+1)}
 for u,v in edges:adj[u].add(v);adj[v].add(u)
 masks=[sum(1<<(v-1)for v in adj[u])for u in adj]
 # Independent-set partition DP: remove an independent subset containing the first remaining vertex.
 ind=[True]*(1<<n)
 for mask in range(1,1<<n):
  t=mask&-mask;i=t.bit_length()-1;other=mask^t;ind[mask]=ind[other] and not(masks[i]&other)
 @functools.lru_cache(None)
 def optimum(mask):
  if not mask:return 0
  if ind[mask]:return 1
  first=mask&-mask;s=mask;res=n
  while s:
   if s&first and ind[s]:res=min(res,1+optimum(mask^s))
   s=(s-1)&mask
  return res
 exact=optimum((1<<n)-1);assert r['exact']['count']==exact
 for mode in ['greedy','dsatur','exact']:
  z=r[mode];assert len(z['colors'])==n and max(z['colors'])==z['count'] and min(z['colors'])>=1
  assert all(z['colors'][u-1]!=z['colors'][v-1]for u,v in edges)
  if mode=='exact':continue
  c={}
  for step in z['steps']:
   def info(u):
    used={c[v]for v in adj[u]if v in c}
    return used,len(used),len(adj[u]),len(adj[u]-c.keys())
   u=min((u for u in adj if u not in c),key=lambda u:(-info(u)[2],u)if mode=='greedy' else (-info(u)[1],-info(u)[3],u))
   used,sat,deg,un=info(u);new=next(i for i in range(1,n+1)if i not in used)
   assert step==dict(vertex=u,color=new,saturation=sat,degree=deg,uncolored=un,used=sorted(used))
   c[u]=new
  assert z['colors']==[c[u]for u in adj]
 return r['greedy']['count'],r['dsatur']['count'],exact
counts=collections.Counter()
for r in R:
 n,d,s=(r[k]for k in ('n','density','seed'));E=[]
 for u,v in itertools.combinations(range(1,n+1),2):
  s=(1664525*s+1013904223)%2**32
  if s*100<d*2**32:E.append([u,v])
 a,b,k=verify(n,E,r);counts.update({'dsaturFewer':b<a,'dsaturMore':b>a,'same':a==b,'greedyOptimal':a==k,'dsaturOptimal':b==k})
rng=random.Random(477);cs=[]
for n in range(1,10):
 for i in range(8):
  e=[[u,v]for u,v in itertools.combinations(range(1,n+1),2)if rng.random()<i/7]
  if e:e.append(e[0][::-1])
  cs.append([n,e])
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.solve(...a))))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
for (n,e),r in zip(cs,out):verify(n,e,r)
print('PASS 108 regenerated graph datasets and 72 fresh graphs (incl complete/empty/duplicates), independent-set partition DP exact chromatic number, witnesses and complete deterministic heuristic trace')
print(dict(counts))
