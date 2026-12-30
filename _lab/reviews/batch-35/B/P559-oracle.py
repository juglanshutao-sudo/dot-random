import random,json,subprocess,itertools,numpy as np
def check(A,start,r):
 n=len(A);D=np.where(np.array(A),1,10**4);np.fill_diagonal(D,0)
 for k in range(n):D=np.minimum(D,D[:,k,None]+D[None,k,:])
 D[D>=10000]=-1
 assert D.tolist()==r['dist'] and D.max(axis=1).tolist()==r['ecc']
 rem=set(range(n));components=[]
 while rem:
  i=min(rem);ids=[j for j in range(n)if D[i,j]>=0];rem-=set(ids);components.append(ids)
 assert [c['ids']for c in r['components']]==components
 def path(p,d):
  assert len(p)==d+1 and len(set(p))==len(p) and all(A[i][j]for i,j in zip(p,p[1:]))
  assert D[p[0],p[-1]]==d
 for c,ids in zip(r['components'],components):
  ecc=D.max(axis=1)[ids];diam=max(ecc);rad=min(ecc)
  assert c['diameter']==diam and c['radius']==rad and c['centers']==[i for i in ids if max(D[i])==rad]
  path(c['path'],diam)
 s=r['sweep'];u=int(np.argmax(D[start]));v=int(np.argmax(D[u]));assert [s['u'],s['v'],s['length']]==[u,v,int(D[u,v])]
 path(s['path'],s['length'])
if __name__=='__main__':
 rng=random.Random(51363);cases=[]
 for _ in range(100):
  n=rng.randint(1,14);p=rng.random();A=[[False]*n for _ in range(n)]
  for i,j in itertools.combinations(range(n),2):A[i][j]=A[j][i]=rng.random()<p
  cases.append([A,rng.randrange(n)])
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([A,s])=>m.solve(A,s))))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (A,s),r in zip(cases,rs):check(A,s,r)
 print('PASS',len(cases),'fresh undirected graphs via independent Floyd-Warshall, components/ecc/radius/diameter/centers/path and deterministic two-sweep tie')
