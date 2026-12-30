import random,json,subprocess,collections
rng=random.Random(240);cases=[[1,[]],[1,[[0,0]]],[2,[[0,1],[0,1]]],[4,[[0,1],[2,3]]]]
for i in range(160):
 n=rng.randrange(1,21);e=[[rng.randrange(n),rng.randrange(n)] for j in range(rng.randrange(0,60))]
 cases.append([n,e])
 # ensure positive cases random trail with repeats and loops
 a=[rng.randrange(n) for j in range(rng.randrange(1,60))]
 cases.append([n,[list(x) for x in zip(a,a[1:])]])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (n,e),r in zip(cases,out):
 deg=collections.Counter(x for uv in e for x in uv);odd=[i for i in range(n) if deg[i]%2]
 connected=set()
 if e:
  connected.add(e[0][0])
  while True:
   new=connected | {v for a,b in e if a in connected or b in connected for v in [a,b]}
   if new==connected:break
   connected=new
 valid=set(deg)==connected and len(odd) in (0,2)
 assert r['valid']==valid and r['odd']==odd and r['degree']==[deg[i] for i in range(n)]
 if valid:
  ids=r['ids'];p=r['path'];assert len(p)==len(e)+1 and sorted(ids)==list(range(len(e)))
  assert all(sorted(e[i])==sorted([p[j],p[j+1]]) for j,i in enumerate(ids))
  assert r['circuit']==(p[0]==p[-1])==(len(odd)==0)
print('PASS 324 multigraphs independent connectivity/degree criterion and exact original edge-ID path witness')
