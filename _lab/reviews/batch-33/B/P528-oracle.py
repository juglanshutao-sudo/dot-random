import json,subprocess,random,itertools
from reference import stabbing_brute
rng=random.Random(8381)
cases=[]
for i in range(150):cases.append([sorted([rng.randint(-5,5),rng.randint(-5,5)]) for _ in range(rng.randrange(17))])
cases.extend([[],[[i,i] for i in range(16)],[[-1000,0],[0,1000]],[[-5,-4],[-4,-1],[-1,0]]])
js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(m.solve)))"
rows=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
for a,z in zip(cases,rows):
 n,_=stabbing_brute(a);p=z['points'];W=[a[i] for i in z['witness']]
 assert len(p)==len(W)==n and all(any(l<=v<=r for v in p)for l,r in a)
 assert all(a[1]<b[0] or b[1]<a[0] for a,b in itertools.combinations(W,2))
 assert z['hits']==[[v for v in p if l<=v<=r] for l,r in a]
print('PASS',len(cases),'fresh exact endpoint-subset enumeration, independently verify disjoint interval lower certificate and coverage')
