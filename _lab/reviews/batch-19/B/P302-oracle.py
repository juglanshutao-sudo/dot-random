import random,json,subprocess,collections
rng=random.Random(302);cases=[]
for _ in range(170):
 coins=rng.sample(range(1,50),rng.randrange(1,12));cases.append([coins,rng.randrange(0,180)])
cases += [[[2,4],3],[[1,3,4],6],[[10000],10000],[[1],10000],[[1,5,7],0]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (coins,n),r in zip(cases,out):
 # Independent shortest unweighted path through amount graph
 d=[None]*(n+1);d[0]=0;q=collections.deque([0])
 while q:
  x=q.popleft()
  for c in coins:
   if x+c<=n and d[x+c] is None:d[x+c]=d[x]+1;q.append(x+c)
 assert r['optimal']['count']==d[-1] and [x['count'] for x in r['trace']]==d
 if d[-1] is not None:assert sum(r['optimal']['coins'])==n and len(r['optimal']['coins'])==d[-1] and all(c in coins for c in r['optimal']['coins'])
 else:assert r['optimal']['coins']==[]
 rem=n;greedy=[]
 for c in sorted(coins,reverse=True):
  k,rem=divmod(rem,c);greedy.extend([c]*k)
 assert r['greedy']==dict(coins=greedy,remaining=rem)
print('PASS 175 cases independent BFS amount graph, all prefix trace and greedy divmod including 10000 items')
