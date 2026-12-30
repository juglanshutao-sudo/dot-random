import random,json,subprocess,itertools
from reference import min_jumps
rng=random.Random(43057);cases=[list(a)for n in range(1,7)for a in itertools.product(range(3),repeat=n)]
cases += [[rng.randrange(0,1001) if i%13==0 else rng.randrange(0,8) for i in range(rng.randint(1,80))]for _ in range(65)]
cases += [[1]*80,[0]*80,[1000]+[0]*79,[3,2,1,0,4],[2,3,1,1,4]]
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(m.solve)))"
rows=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
for a,r in zip(cases,rows):
 d=[-1 if v is None else v for v in min_jumps(a)]
 assert r['dp']==r['level']==d and r['count']==d[-1]
 front=[]
 for k in range(max(d)+1):
  ids=[i for i,x in enumerate(d)if x==k];assert ids==list(range(min(ids),max(ids)+1));front.append([min(ids),max(ids)])
 assert r['frontiers']==front
 for key in ['dpPrev','gPrev']:
  for i,j in enumerate(r[key]):
   if i and d[i]>=0:assert 0<=j<i and i<=j+a[j] and d[j]+1==d[i]
   else:assert j==-1
 for key in ['dpPath','greedyPath']:
  p=r[key]
  if d[-1]<0:assert p==[]
  else:assert p[0]==0 and p[-1]==len(a)-1 and len(p)==d[-1]+1 and all(i<j<=i+a[i] for i,j in zip(p,p[1:]))
print('PASS',len(cases),'fresh arrays via independent explicit BFS edges, every distance/frontier/predecessor/path and unreachable')
