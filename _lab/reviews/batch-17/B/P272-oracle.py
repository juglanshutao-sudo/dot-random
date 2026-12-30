import random,json,subprocess,math
rng=random.Random(272);cases=[]
for _ in range(140):
 m=rng.randrange(1,5);cases.append([[rng.randrange(-30,30),rng.randrange(1,15)] for i in range(m)])
for _ in range(20):
 x=rng.randrange(10**70);cases.append([[x%k,k] for k in [10**60+7,10**70+13,10**80+33]])
cases += [[[0,1]],[[1,2],[0,2]],[[1,4],[3,6]]]
js="""const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>M.solve(s.map(([a,b])=>[BigInt(a),BigInt(b)]))),(k,v)=>typeof v==='bigint'?v.toString():v))"""
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps([[[str(a),str(b)] for a,b in c] for c in cases]).encode()))
for c,r in zip(cases,out):
 a,m=0,1;ok=True
 for i,(b,n) in enumerate(c):
  g=math.gcd(m,n);z=r['trace'][i]
  assert int(z['a'])==a and int(z['m'])==m and int(z['g'])==g
  if (b-a)%g:assert not z['ok'];ok=False;break
  period=math.lcm(m,n)
  if period<100000:
   candidate=next(k for k in range(a,period,m) if k%n==b%n)
  else:
   t=((b-a)//g*pow(m//g,-1,n//g))%(n//g) if n//g>1 else 0
   candidate=(a+m*t)%period
  assert z['ok'] and int(z['next'])==candidate and int(z['period'])==period;a,m=candidate,period
 assert ok==r['ok']
 if ok:assert int(r['x'])==a and int(r['period'])==m and all(a%n==b%n for b,n in c)
print('PASS 163 exact CRT cases independent brute congruence and Python modular inverse including multi-hundred-digit periods')
