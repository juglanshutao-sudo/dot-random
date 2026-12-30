import random,json,subprocess
r=random.Random(53);Q=[]
for i in range(150):
 n=r.randrange(1,257);a=[r.randint(-10000,10000) if i%2 else r.randint(-2,2) for j in range(n)]
 qs=[]
 for j in range(50):
  l=r.randrange(n+1);end=r.randrange(l,n+1);v=r.choice(a) if j%3 else r.randint(-10000,10000)
  k=r.randrange(end-l) if end>l else None
  qs.append([l,end,v,k])
 Q.append([a,qs])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,q])=>{let t=M.build(a);return q.map(([l,r,v,k])=>[M.rank(t,l,r,v).value,k===null?null:M.kth(t,l,r,k).value])})))"],input=json.dumps(Q).encode()))
for (a,qs),out in zip(Q,R):
 for (l,u,v,k),(rank,kth) in zip(qs,out):
  assert rank==a[l:u].count(v) and kth==(None if k is None else sorted(a[l:u])[k])
print('PASS 150 arrays ×50 independent range count and sorted slice order statistics; signed sparse values, duplicate ranks, empty intervals')
