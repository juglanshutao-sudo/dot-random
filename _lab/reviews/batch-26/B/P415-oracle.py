import random,json,subprocess
r=random.Random(75);Q=[[[i-1 for i in range(100)],99,70],[[-1]+[0]*99,98,99],[[-1],0,0]]
for i in range(220):
 n=r.randrange(1,101);perm=r.sample(range(n),n);p=[-1]*n
 for j in range(1,n):p[perm[j]]=r.choice(perm[:j])
 Q.append([p,r.randrange(n),r.randrange(n)])
O=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
for (p,u,v),z in zip(Q,O):
 def chain(k):
  a=[]
  while k!=-1:a.append(k);k=p[k]
  return a
 pa,pb=chain(u),chain(v);assert z['lca']==next(k for k in pa if k in pb)
 assert z['pa']==pa and z['pb']==pb and z['depth']==[len(chain(i))-1 for i in range(len(p))]
 for j,row in enumerate(z['up']):
  for i,k in enumerate(row):
   a=chain(i);assert k==a[min(2**j,len(a)-1)]
print('PASS 223 independent parent-chain LCA depths and every ancestor doubling entry, arbitrary root labels and 100 chain')
