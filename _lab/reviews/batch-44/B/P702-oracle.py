import json,random,subprocess
import numpy as np
from reference import weighted_cover
def check(A,B,E,r):
 opt,_=weighted_cover(A,B,E);assert r['cost']==r['flow']==opt;L=set(r['left']);R=set(r['right']);assert sum(A[i]for i in L)+sum(B[i]for i in R)==opt and all(i in L or j in R for i,j in E)
 n,m=len(A),len(B);s=n+m;t=s+1;N=t+1;cap=np.zeros((N,N),dtype=int);cap[s,:n]=A;cap[n:n+m,t]=B;inf=sum(A+B)+1;assert inf==r['inf']
 for i,j in E:cap[i,n+j]=inf
 flow=0
 for st in r['steps']:
  path=st['path'];assert path[0]==s and path[-1]==t and len(set(path))==len(path);edges=list(zip(path,path[1:]));w=min(cap[u,v]for u,v in edges);assert w>0 and st['w']==w
  for u,v in edges:cap[u,v]-=w;cap[v,u]+=w
  flow+=w;assert flow==st['flow']
 reach={s};q=[s]
 for u in q:
  for v in range(N):
   if cap[u,v]>0 and v not in reach:reach.add(v);q.append(v)
 assert t not in reach and reach==set(r['reachable'])
if __name__=='__main__':
 rng=random.Random(702);cases=[[[],[],[]],[[0],[5],[[0,0]]],[[3,5],[2,4],[[0,0],[1,0],[1,1]]]]
 for _ in range(100):
  n=rng.randrange(8);m=rng.randrange(8);A=[rng.randrange(1001)for i in range(n)];B=[rng.randrange(1001)for i in range(m)];p=rng.random();E=[[i,j]for i in range(n)for j in range(m)if rng.random()<p];cases.append([A,B,E])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (a,b,e),r in zip(cases,out):check(a,b,e,r)
 print('PASS 103 fresh weighted bipartite graphs exhaustive all vertex subsets; min cover and residual augment-path/flow cut certificate exact')
