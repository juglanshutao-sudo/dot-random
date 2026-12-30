import random,json,subprocess
rng=random.Random(256);cases=[]
for _ in range(150):
 n=rng.randrange(0,80);ints=[]
 for i in range(n):
  a=rng.randrange(-100,100);b=a+rng.randrange(0,40);ints.append([a,b])
 a=rng.randrange(-120,120);b=a+rng.randrange(0,50)
 cases.append([ints,[a,b],'closed']);cases.append([[x for x in ints if x[1]>x[0]],[a,max(a+1,b)],'half'])
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (ints,q,mode),r in zip(cases,out):
 hit=lambda a,b: max(a[0],b[0])<=min(a[1],b[1]) if mode=='closed' else max(a[0],b[0])<min(a[1],b[1])
 expected=[i for i,x in enumerate(ints) if hit(x,q)]
 assert sorted(r['ids'])==expected
 assert sorted(x['id'] for x in r['trace'] if x['action']=='命中')==expected
 def check(x):
  if x is None:return []
  left=check(x['left']);right=check(x['right']);index=x['id']
  assert ints[index]==[x['l'],x['r']]
  assert all((ints[i][0],i)<(x['l'],index) for i in left) and all((ints[i][0],i)>(x['l'],index) for i in right)
  a=left+[index]+right;assert x['max']==max(ints[i][1] for i in a)
  return a
 assert sorted(check(r['root']))==list(range(len(ints)))
print('PASS 300 independent direct-overlap queries incl closed points/half-open contacts, subtree max and BST invariant')
