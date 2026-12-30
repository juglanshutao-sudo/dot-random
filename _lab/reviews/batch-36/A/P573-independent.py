from common import *
import numpy as np,itertools,math
from functools import lru_cache
@lru_cache(None)
def tours(n):
 # Symmetric Euclidean cycles reversal-equivalent; use NumPy permutations, no DP.
 a=np.array([q for q in itertools.permutations(range(1,n)) if q[0]<q[-1]],dtype=np.int16);z=np.zeros((len(a),1),dtype=np.int16);return np.hstack((z,a,z))
def ref(a):
 p=np.array(a);d=np.linalg.norm(p[:,None,:]-p[None,:,:],axis=2);q=tours(len(a));best=np.min(d[q[:,:-1],q[:,1:]].sum(axis=1))
 rem=set(range(1,len(a)));nn=[0]
 while rem:
  j=min(rem,key=lambda j:(int(np.sum((p[nn[-1]]-p[j])**2)),j));nn.append(j);rem.remove(j)
 nn.append(0);return d,best,nn,float(d[nn[:-1],nn[1:]].sum())
def check(a,r):
 n=len(a);d,best,nn,nc=ref(a);assert r['nn']==nn and abs(r['nnCost']-nc)<1e-8 and abs(r['cost']-best)<1e-8
 for k in ['nn','opt']:
  q=r[k];assert q[0]==q[-1]==0 and sorted(q[:-1])==list(range(n))
  assert abs(d[q[:-1],q[1:]].sum()-r['nnCost' if k=='nn' else 'cost'])<1e-8
 assert r['states']==1+(n-1)*2**(n-2) and r['updates']==n-1+(n-1)*(n-2)*2**(n-3) and r['checks']==n*(n-1)//2
 if 'oracle' in r:assert r['oracle']['tours']==math.factorial(n-1) and abs(r['oracle']['cost']-best)<1e-8
 return len(tours(n))
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='eb196d95d3e56721ea50189f19802b5eb3aaa437b0350a127b6a120dfcbf1e84'
 raw=json.loads((p/'evidence/experiment.json').read_text());assert len(raw)==72
 rng=random.Random(573);cases=[[[0,0],[1,0],[1,1],[0,1]],[[0,0],[10,0],[20,0],[-10,0]],[[10000,10000],[-10000,10000],[10000,-10000],[-10000,-10000]]]
 for n in range(3,11):
  for _ in range(4):cases.append([list(divmod(z,201)) for z in rng.sample(range(201**2),n)])
 got=candidate(p,'const M=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(a=>({...M.solve(a),oracle:M.brute(a)}))))')
 count=sum(check(r['a'],r) for r in raw)+sum(check(a,r) for a,r in zip(cases,got));print('PASS 72 archive +35 extra',count,'undirected canonical permutations, closed witnesses, NN order/tie and DP formula metrics')
