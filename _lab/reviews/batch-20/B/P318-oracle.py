import random,json,subprocess,functools
rng=random.Random(318);cases=[]
for _ in range(145):cases.append([rng.randrange(1,100) for i in range(rng.randrange(2,13))])
cases += [[1000000]*33,[10,30,5,60],[1,1],[1,2,3,4,5]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.solve),(k,v)=>typeof v==='bigint'?v.toString():v))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for p,r in zip(cases,out):
 n=len(p)-1
 @functools.lru_cache(None)
 def rec(i,j):
  if j==i:return 0,'A'+str(i+1),-1
  options=[]
  for k in range(i,j):
   a,aa,_=rec(i,k);b,bb,_=rec(k+1,j)
   options.append((a+b+p[i]*p[k+1]*p[j+1],k,'('+aa+' × '+bb+')'))
  c,k,s=min(options);return c,s,k
 c,s,k=rec(0,n-1)
 assert r['cost']==str(c) and r['parentheses']==s and r['left']==str(sum(p[0]*p[k+1]*p[k+2] for k in range(n-1)))
 for i in range(n):
  for j in range(i,n):
   c,s,k=rec(i,j);assert r['table'][i][j]==str(c) and r['split'][i][j]==k
 assert sum(int(x['cost']) for x in r['steps'])==int(r['cost']) and len(r['steps'])==n-1
print('PASS 149 independent memoized matrix-chain optimal costs/splits/all intervals and exact BigInt extreme')
