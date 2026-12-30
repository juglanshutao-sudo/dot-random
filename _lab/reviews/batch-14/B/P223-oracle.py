import random,json,subprocess,numpy as np
rng=random.Random(223); cases=[]
for i in range(155):
 n=rng.randrange(1,20);order=list(range(n));rng.shuffle(order)
 e=[[u,v] for j,u in enumerate(order) for v in order[j+1:] if rng.random()<.25];rng.shuffle(e);cases.append([n,e])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (n,e),r in zip(cases,out):
 def closure(es):
  a=np.eye(n,dtype=bool)
  for u,v in es:a[u,v]=1
  for k in range(n):a|=a[:,k,None]&a[None,k,:]
  return a
 a=closure(e); b=closure(r['kept']); assert np.array_equal(a,b)
 assert set(map(tuple,e))==set(map(tuple,r['kept']))|{tuple(z['edge']) for z in r['removed']}
 assert len(r['order'])==n and all(r['order'].index(u)<r['order'].index(v) for u,v in e)
 for u,v in r['kept']:
  c=closure([x for x in r['kept'] if x!=[u,v]]);assert not c[u,v]
 for z in r['removed']:
  p=z['path'];assert [p[0],p[-1]]==z['edge'] and all([u,v] in r['kept'] for u,v in zip(p,p[1:]))
print('PASS 155 independently generated DAGs, same transitive closure, every kept edge essential, path witnesses valid')
