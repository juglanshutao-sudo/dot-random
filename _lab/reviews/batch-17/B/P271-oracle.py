import random,json,subprocess
rng=random.Random(271);cases=[[],[0],[0]*256,list(range(256)),list(range(256,0,-1)),[2,1,3,2,4]]
for _ in range(160):cases.append([rng.randrange(-10,11) for i in range(rng.randrange(0,90))])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.solve)))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for a,r in zip(cases,out):
 dp=[]
 for i,v in enumerate(a):
  dp.append(1+max((dp[j] for j in range(i) if a[j]<v),default=0))
  t=r['trace'][i]
  assert t['length']==max(dp) and t['slot']==dp[-1]-1
  assert t['prev']==-1 if dp[-1]==1 else 0<=t['prev']<i and a[t['prev']]<v and dp[t['prev']]==dp[-1]-1
 ids=r['indices'];assert len(ids)==max(dp,default=0) and ids==sorted(set(ids)) and [a[i] for i in ids]==r['values']
 assert all(a[x]<a[y] for x,y in zip(ids,ids[1:]))
print('PASS 166 independent quadratic DP all prefix LIS lengths and reconstructed path, equality and max length')
