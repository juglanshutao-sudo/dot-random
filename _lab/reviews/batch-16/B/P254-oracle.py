import random,json,subprocess,collections
rng=random.Random(254);cases=[[1,[[0,0]]],[2,[[0,1],[0,1]]],[4,[[1,2],[2,3],[3,1]]]]
for _ in range(125):
 n=rng.randrange(1,41);s=set()
 for i in range(rng.randrange(0,80)):
  a,b=rng.randrange(n),rng.randrange(n);s.add(tuple(sorted((a,b))))
 cases.append([n,list(map(list,s))])
 cases.append([n,[list(x) for x in s if x[0]%2!=x[1]%2]])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (n,e),r in zip(cases,out):
 # independent test with two-layer parity graph: odd walk returns to same node opposite parity.
 adj=[[] for _ in range(2*n)]
 for a,b in e:
  for parity in [0,1]:
   x=2*a+parity;y=2*b+1-parity;adj[x].append(y);adj[y].append(x)
 ok=True
 for i in range(n):
  seen={2*i};s=[2*i]
  while s:
   for v in adj[s.pop()]:
    if v not in seen:seen.add(v);s.append(v)
  if 2*i+1 in seen:ok=False;break
 assert r['ok']==ok
 if ok:assert all(r['color'][a] in [0,1] and r['color'][b] in [0,1] and r['color'][a]!=r['color'][b] for a,b in e)
 else:
  c=r['cycle'];assert c[0]==c[-1] and (len(c)-1)%2==1 and len(set(c[:-1]))==len(c)-1
  es={tuple(sorted(x)) for x in e};assert all(tuple(sorted((a,b))) in es for a,b in zip(c,c[1:]))
print('PASS 253 multigraphs parity-expanded reachability and odd simple closed cycle witness')
