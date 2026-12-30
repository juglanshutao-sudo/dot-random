import random,json,subprocess
rng=random.Random(222)
cases=[[],[0],[-1],[0,0,0],[-1,-1],[-3,0,0,-2],[1000000]*200]
for _ in range(160):cases.append([rng.randrange(-5,6) for i in range(rng.randrange(1,35))])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.solve)))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for a,r in zip(cases,out):
 def best(limits):
  z=max(limits,key=lambda z:(z[2],-z[0],-z[1]),default=None)
  return None if z is None else dict(l=z[0],r=z[1],sum=z[2])
 prefix=[0]
 for x in a:prefix.append(prefix[-1]+x)
 allpairs=[]
 for j,t in enumerate(r['trace']):
  ending=[(i,j,prefix[j+1]-prefix[i]) for i in range(j+1)]
  allpairs.extend(ending)
  assert t['ending']==best(ending) and t['best']==best(allpairs)
  assert t['restart']==a[j]
  if j:assert t['extend']==r['trace'][j-1]['ending']['sum']+a[j]
 assert len(r['trace'])==len(a) and r['best']==best(allpairs)
print('PASS 167 arrays exhaustive all subarray/prefix/ending optimal ties and empty')
