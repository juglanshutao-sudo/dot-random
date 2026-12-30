import random,json,subprocess,numpy as np
rng=random.Random(314);cases=[];truth=[]
for _ in range(170):
 n=rng.randrange(1,61);parents=[]
 for i in range(n):parents.append(sorted(rng.sample(range(i),rng.randrange(0,min(i,8)+1))))
 A=np.eye(n,dtype=bool)
 for i,ps in enumerate(parents):
  for p in ps:A[i,p]=1
 for k in range(n):A|=A[:,k,None]&A[None,k,:]
 source='\n'.join('n'+str(i)+': '+' '.join('n'+str(p) for p in ps) for i,ps in enumerate(parents))
 for _ in range(3):
  a,b=rng.randrange(n),rng.randrange(n);cases.append([source,'n'+str(a),'n'+str(b)])
  common=np.flatnonzero(A[a]&A[b]);bases=[i for i in common if not any(j!=i and A[j,i] for j in common)]
  truth.append(dict(nodes=[dict(id='n'+str(i),parents=['n'+str(j) for j in ps],a=bool(A[a,i]),b=bool(A[b,i]),base=i in bases) for i,ps in enumerate(parents)],common=['n'+str(i) for i in common],bases=['n'+str(i) for i in bases]))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert out==truth
print('PASS 510 independent boolean transitive reachability/partial order maximal common ancestor incl disjoint/multiple/self')
