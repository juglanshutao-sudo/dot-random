import random,itertools,json,subprocess
rng=random.Random(287);cases=[]
for _ in range(150):
 n=rng.randrange(1,9);cl=[tuple(rng.choice([-1,1])*rng.randrange(1,n+1) for j in range(2)) for i in range(rng.randrange(0,35))];cases.append([n,cl])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (n,cl),r in zip(cases,out):
 def good(a):
  return all(any(a[abs(v)-1]==(v>0) for v in c) for c in cl)
 sats=[x for x in itertools.product([False,True],repeat=n) if good(x)]
 assert r['ok']==bool(sats)
 es={(-a,b) for a,b in cl}|{(-b,a) for a,b in cl}
 assert set(map(tuple,r['edges']))==es
 if r['ok']:assert good(r['assignment'])
 else:
  v=r['conflict'];p,q=r['paths'];assert (p[0],p[-1],q[0],q[-1])==(v,-v,-v,v)
  assert all((a,b) in es for path in [p,q] for a,b in zip(path,path[1:]))
print('PASS 150 independent 2-SAT truth-table exhaustive and valid conflict implication witnesses')
