import json,math,itertools,numpy as np
from pathlib import Path
from functools import lru_cache
@lru_cache(None)
def tours(n):
 return np.array([(0,)+p+(0,)for p in itertools.permutations(range(1,n))if p[0]<p[-1]],dtype=np.int16)
def best(P):
 P=np.array(P);d=np.linalg.norm(P[:,None,:]-P[None,:,:],axis=2);p=tours(len(P));cost=d[p[:,:-1],p[:,1:]].sum(axis=1)
 return cost.min(),d
def check(r):
 n=len(r['a']);v,d=best(r['a']);assert abs(v-r['cost'])<1e-8 and abs(v-r['oracle']['cost'])<1e-8
 for k in ['opt','nn']:
  p=r[k];assert p[0]==p[-1]==0 and sorted(p[:-1])==list(range(n))
  assert abs(sum(d[i,j]for i,j in zip(p,p[1:]))-r['cost'if k=='opt'else'nnCost'])<1e-8
 unused=set(range(1,n));q=[0]
 while unused:
  j=min(unused,key=lambda v:(d[q[-1],v],v));q.append(j);unused.remove(j)
 assert q+[0]==r['nn'] and abs(max(0,r['nnCost']/v-1)-r['gap'])<1e-10
 assert r['oracle']['tours']==math.factorial(n-1)
if __name__=='__main__':
 r=json.load(open('evidence/experiment.json'))
 for a in r:check(a)
 print('PASS',len(r),'archived tours via vectorized all undirected permutations (orientation symmetry), both route costs, nearest neighbor ties and exact count')
