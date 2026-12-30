import json,subprocess,random,itertools
rng=random.Random(224);cases=[]
for _ in range(150):
 n=rng.randrange(1,6);m=rng.randrange(1,6)
 L=[rng.sample(range(m),rng.randrange(m+1)) for i in range(n)]
 R=[rng.sample(range(n),rng.randrange(n+1)) for j in range(m)]
 cases.append([L,R])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (L,R),r in zip(cases,out):
 n,m=len(L),len(R)
 def held(a):return [a.index(j) if j in a else -1 for j in range(m)]
 def blocking(a):
  b=held(a);res=[]
  for i in range(n):
   for j in range(m):
    if j in L[i] and i in R[j] and a[i]!=j and (a[i]==-1 or L[i].index(j)<L[i].index(a[i])) and (b[j]==-1 or R[j].index(i)<R[j].index(b[j])):res.append((i,j))
  return res
 def legal(a):
  js=[j for j in a if j>=0]
  return len(js)==len(set(js)) and all(i in R[j] for i,j in enumerate(a) if j>=0)
 allmatch=[a for a in itertools.product(*[[-1]+l for l in L]) if legal(a)]
 stable=[a for a in allmatch if not blocking(a)];assert stable
 a=r['match'];assert tuple(a) in stable and held(a)==r['held'] and not r['blocking']
 for s in stable:
  for i in range(n):
   rank=lambda j:L[i].index(j) if j>=0 else len(L[i])
   assert rank(a[i])<=rank(s[i])
 maximal=max(sum(j>=0 for j in t) for t in allmatch);assert r['max']==maximal
 q=[r['maxHeld'].index(i) if i in r['maxHeld'] else -1 for i in range(n)]
 assert tuple(q) in allmatch and sum(j>=0 for j in q)==maximal
print('PASS 150 independent incomplete-preference cases exhaustive feasible/stable matching, proposer optimality and maximum cardinality')
