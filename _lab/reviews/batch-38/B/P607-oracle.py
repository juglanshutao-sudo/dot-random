import json,math,random,subprocess
rng=random.Random(1008);cases=list(range(300))+[rng.randrange(10**120)for _ in range(90)]
for b in [10,100,200,399]:
 k=2**(b//2);cases += [k*k-1,k*k,k*k+1]
cases += [10**120-1]
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(n=>m.solve(BigInt(n))),(k,v)=>typeof v==='bigint'?String(v):v))"
rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(list(map(str,cases))),text=True,capture_output=True,check=True).stdout)
for n,z in zip(cases,rs):
 root=math.isqrt(n);assert int(z['bit'])==int(z['newton'])==root and int(z['rem'])==n-root*root
 prefix=0;prior=0
 for q in z['bitSteps']:
  prefix=prefix*4+int(q['pair'],2);r=math.isqrt(prefix);assert int(q['root'])==r and int(q['rem'])==prefix-r*r
  assert int(q['trial'])==4*prior+1 and q['chosen']==bool(r%2);prior=r
 assert prefix==n
 prev=None
 for q in z['newtonSteps']:
  x,y,v=(int(q[k])for k in ['x','y','q']);assert v==n//x and y==(x+v)//2
  if prev is not None:assert x==prev
  prev=y
 if n:assert int(z['newtonSteps'][-1]['x'])==root and prev>=root
 else:assert not z['newtonSteps']
print('PASS',len(cases),'fresh integers, Python exact isqrt, every binary prefix certificate and Newton quotient/termination')
