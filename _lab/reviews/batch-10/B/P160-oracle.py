import json,random,subprocess,math,collections
rng=random.Random(33)
cases=[[1,[]],[1,[[0,0,-1]]],[3,[[0,1,1],[1,2,1],[2,1,-3]]],[3,[[0,1,0],[1,0,0],[1,2,-2]]]]
for i in range(120):
 n=rng.randrange(1,13);e=[[a,b,rng.randrange(-4,11)]for a in range(n)for b in range(n)if rng.random()<.2];cases.append([n,e])
for i in range(40):
 n=rng.randrange(1,9);e=[[a,b,rng.randrange(-4,11)]for a in range(n)for b in range(a+1,n)if rng.random()<.5];cases.append([n,e])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([n,e])=>{let r=M.solve(n,e);return{r,p:Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>M.path(r,i,j)))}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
def bellman(n,e,s):
 d=[math.inf]*n;d[s]=0
 for i in range(n-1):
  for a,b,w in e:
   if d[a]+w<d[b]:d[b]=d[a]+w
 Q=[b for a,b,w in e if d[a]+w<d[b]];bad=set(Q)
 for a in Q:
  for x,y,w in e:
   if x==a and y not in bad:bad.add(y);Q.append(y)
 return d,bad
fin=neg=un=stages=0
for (n,e),z in zip(cases,o):
 r=z['r'];E={(a,b):w for a,b,w in e}
 for s in range(n):
  d,bad=bellman(n,e,s)
  for t in range(n):
   p=z['p'][s][t];assert r['bad'][s][t]==(t in bad)
   if t in bad:assert p==dict(status='negative',cost=None,path=[]);neg+=1
   elif d[t]==math.inf:assert p==dict(status='unreachable',cost=None,path=[]);un+=1
   else:
    path=p['path'];assert p['status']=='finite'and p['cost']==r['d'][s][t]==d[t] and path[0]==s and path[-1]==t and sum(E[a,b]for a,b in zip(path,path[1:]))==d[t]
    assert len(path)==len(set(path));fin+=1
 # Independent brute all simple DAG paths (strict increasing endpoints) at each allowed internal vertex stage.
 if all(a<b for a,b,w in e):
  for k,D in enumerate(r['stages']):
   for s in range(n):
    best={s:0}
    def visit(a,c):
     for x,b,w in e:
      if x!=a:continue
      best[b]=min(best.get(b,math.inf),c+w)
      if b<k:visit(b,c+w)
    visit(s,0)
    assert D[s]==[best.get(t)for t in range(n)],(n,e,k,s,D[s],best)
   stages+=1
print(len(cases),'independent Bellman-Ford affected propagate; finite',fin,'negative',neg,'unreachable',un,'path classifications and',stages,'DAG stages via path enumeration')
