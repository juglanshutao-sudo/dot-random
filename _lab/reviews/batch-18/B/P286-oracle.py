import random,json,subprocess
rng=random.Random(286);cases=[]
for _ in range(90):
 n=rng.randrange(1,257);vals=[rng.randrange(-1000000,1000001) for i in range(n)];ops=[]
 for j in range(20):
  if rng.random()<.4:ops.append(['u',rng.randrange(n),rng.randrange(-1000000,1000001)])
  else:a,b=sorted(rng.choices(range(n),k=2));ops.append(['q',a,b])
 cases.append([vals,ops])
js="""const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([a,ops])=>{let t=M.build(a);return ops.map(([o,i,j])=>o==='u'?M.update(t,i,j):M.query(t,i,j))})))"""
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
q=0
for (a,ops),rs in zip(cases,out):
 for (o,i,j),r in zip(ops,rs):
  if o=='u':
   a[i]=j;assert r[0]['l']==r[0]['r']==i and r[-1]['l']==0 and r[-1]['r']==len(a)-1
   for z in r:
    v=a[z['l']:z['r']+1];assert (z['min'],z['max'])==(min(v),max(v)) and z['l']<=i<=z['r']
  else:
   assert (r['min'],r['max'])==(min(a[i:j+1]),max(a[i:j+1]));q+=1
   for z in r['trace']:
    l,h=z['l'],z['r'];v=a[l:h+1];assert (z['min'],z['max'])==(min(v),max(v))
    assert z['action']==('不相交' if h<i or l>j else '完整覆盖' if i<=l<=h<=j else '分裂')
print('PASS 90 arrays/1800 updates and queries; direct slice extrema and every trace range, queries',q)
