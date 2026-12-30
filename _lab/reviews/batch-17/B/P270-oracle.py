import random,json,subprocess
rng=random.Random(270);cases=[]
for _ in range(150):
 n=rng.randrange(1,25);e=[[i,j] for i in range(n) for j in range(i+1,n) if rng.random()<rng.uniform(.04,.3)]
 rng.shuffle(e);cases.append([n,e])
cases += [[40,[[i,i+1] for i in range(39)]],[1,[]],[4,[[0,1],[2,3]]]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (n,e),r in zip(cases,out):
 def components(edges,skip=None):
  groups=[{i} for i in range(n) if i!=skip]
  for a,b in edges:
   if skip in [a,b]:continue
   x=next(g for g in groups if a in g);y=next(g for g in groups if b in g)
   if x is not y:groups.remove(y);x.update(y)
  return len(groups)
 original=components(e)
 assert sorted(r['bridges'])==[i for i in range(len(e)) if components(e[:i]+e[i+1:])>original]
 assert sorted(r['cuts'])==[i for i in range(n) if components(e,i)>original]
 assert sorted(r['disc'])==list(range(n)) and all(l<=d for l,d in zip(r['low'],r['disc']))
print('PASS 153 simple graphs independent edge/vertex deletion connected-component oracle; all cut/bridge IDs')
