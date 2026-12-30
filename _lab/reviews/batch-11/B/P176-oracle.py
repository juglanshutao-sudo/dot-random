import random,json,subprocess,itertools
import numpy as np
from scipy.optimize import linear_sum_assignment
rng=random.Random(55);cases=[[[0]],[[-10000]],[[10000]*12 for _ in range(12)],[[-10000]*12 for _ in range(12)]]
for i in range(120):
 n=rng.randrange(1,13);cases.append([[rng.choice([rng.randrange(-10000,10001),rng.randrange(-3,4),0])for j in range(n)]for k in range(n)])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(M.solve)))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
brutes=0;aug=0
for c,r in zip(cases,o):
 n=len(c);C=np.array(c,dtype=np.int64);a=r['assignment'];assert sorted(a)==list(range(n))
 I,J=linear_sum_assignment(C);val=int(C[I,J].sum())
 if n<=7:
  b=min(sum(c[i][j]for i,j in enumerate(p))for p in itertools.permutations(range(n)));assert b==val;brutes+=1
 assert r['cost']==val==sum(c[i][j]for i,j in enumerate(a))
 u=np.array(r['u']);v=np.array(r['v']);red=C-u[:,None]-v[None,:]
 assert np.all(red>=0) and all(red[i,j]==0 for i,j in enumerate(a)) and sum(u)+sum(v)==val
 last=0
 for z in r['trace']:
  if z['event']!='augment':continue
  k=z['row']+1;am=z['matching'];pairs=[(i,j)for j,i in enumerate(am)if i>=0]
  assert sorted(i for i,j in pairs)==list(range(k))and len({j for i,j in pairs})==k
  ii,jj=linear_sum_assignment(C[:k]);assert sum(c[i][j]for i,j in pairs)==int(C[ii,jj].sum())
  assert k==last+1;last=k;aug+=1
 assert last==n
print(len(cases),'assignment matrices scipy Hungarian-independent compare and final dual certificate,',brutes,'small brute permutations,',aug,'prefix augmentation rectangular optima')
