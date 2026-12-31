import json,subprocess,random,numpy as np
def ref(n,edges):
 adj=[[]for _ in range(n)]
 for u,v,w in edges:adj[u].append(v);adj[v].append(u)
 p=[-1]+[-2]*(n-1);q=[0]
 for u in q:
  for v in adj[u]:
   if p[v]==-2:p[v]=u;q.append(v)
 m=len(edges);M=np.arange(1<<m,dtype=np.int64);taken=np.zeros(len(M),dtype=np.int64);valid=np.ones(len(M),bool);weight=np.zeros(len(M),dtype=np.int64)
 for i,(u,v,w)in enumerate(edges):
  occ=(M&(1<<i))!=0;mask=(1<<u)|(1<<v);valid&=~(occ&((taken&mask)!=0));taken|=np.where(occ,mask,0);weight+=np.where(occ,w,0)
 free=[];blocked=[]
 for i in range(n):
  descendants=set()
  for j in range(n):
   k=j
   while k>=0 and k!=i:k=p[k]
   if k==i:descendants.add(j)
  allowed=sum(1<<k for k,(u,v,w)in enumerate(edges)if u in descendants and v in descendants)
  sub=valid&((M&~allowed)==0);free.append(int(weight[sub].max()));blocked.append(int(weight[sub&((taken&(1<<i))==0)].max()))
 return free[0],free,blocked,p
def check(n,e,r):
 k,free,blocked,p=ref(n,e);assert r['cost']==k and r['free']==free and r['blocked']==blocked and r['parent']==p
 S=r['chosen'];uv=[x for i in S for x in e[i][:2]];assert len(set(uv))==len(uv)and sum(e[i][2]for i in S)==k
if __name__=='__main__':
 rng=random.Random(656);cases=[[1,[]],[14,[[0,i,-1]for i in range(1,14)]],[14,[[i-1,i,1000]for i in range(1,14)]]]
 for _ in range(96):
  n=rng.randrange(1,15);q=[0]+rng.sample(range(1,n),n-1);e=[[q[i],rng.choice(q[:i]),rng.randrange(-1000,1001)]for i in range(1,n)];rng.shuffle(e);cases.append([n,e])
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(v=>M.solve(...v))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (n,e),r in zip(cases,out):check(n,e,r)
 print('PASS 99 fresh weighted trees, exhaustive all edge subsets, rooted subtree free/blocked states and exact disjoint edge witness')
