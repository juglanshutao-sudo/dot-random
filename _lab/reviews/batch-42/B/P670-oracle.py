import numpy as np,json,subprocess,random
from collections import deque
def ref(n,e,reflexive):
 A=np.zeros((n,n),bool)
 for u,v in e:A[u,v]=True
 B=A.copy()
 if reflexive:np.fill_diagonal(B,True)
 def bits(M):return [str(sum(1<<i for i,v in enumerate(row)if v))for row in M]
 initial=bits(B);updates=0
 for k in range(n):
  updates+=int(B[:,k].sum());B|=np.outer(B[:,k],B[k,:])
 # independent set reachability scan count from final matrix.
 scans=sum(int(A[v].sum()) for i in range(n)for v in range(n)if B[i,v])
 return dict(rows=bits(B),bfs=bits(B),initial=initial,tests=n*n,updates=updates,scans=scans),B.astype(int).tolist()
if __name__=='__main__':
 rng=random.Random(670);cases=[[64,[[0,63]],False],[64,[[0,63]],True],[64,[[i,(i+1)%64]for i in range(64)],False],[1,[],False],[1,[],True],[1,[[0,0]],False]]
 for _ in range(100):
  n=rng.randrange(1,65);p=rng.random()*.6;e=[[i,j]for i in range(n)for j in range(n)if rng.random()<p];cases.append([n,e,rng.choice([False,True])])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v)),(k,v)=>typeof v==='bigint'?String(v):v))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for a,r in zip(cases,out):assert ref(*a)[0]==r
 print('PASS 106 fresh directed graphs with both path conventions, independent Boolean outer-product closure and initial/reachability bits, exact OR/test/scan counters')
