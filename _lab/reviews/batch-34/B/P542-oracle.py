import random,json,subprocess,statistics
rng=random.Random(7424)
cases=[[rng.randrange(-10**9,10**9+1) for _ in range(rng.randint(1,200))]for _ in range(85)]
cases += [list(range(200)),list(range(199,-1,-1)),[0]*200,[-10**9,10**9,-10**9,10**9,0]]
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(m.stream)))"
r=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout);cnt=0
for a,rows in zip(cases,r):
 for i,z in enumerate(rows):
  s=a[:i+1];lo=z['lo'];hi=z['hi']
  assert z['x']==a[i] and z['median']==z['ref']==statistics.median(s)
  assert sorted(lo+hi)==z['sorted']==sorted(s)
  assert len(lo)-len(hi) in [0,1] and (not hi or max(lo)<=min(hi))
  for h,lower in [(lo,True),(hi,False)]:
   assert all((h[(i-1)//2]>=h[i] if lower else h[(i-1)//2]<=h[i])for i in range(1,len(h)))
  cnt+=1
print('PASS',len(cases),'fresh sequences,',cnt,'prefixes sorted median and independent heap membership/order/balance')
