import json,subprocess,random,numpy as np
def ref(p):
 n=len(p);adj=[[]for _ in p]
 for i in range(1,n):adj[i].append(p[i]);adj[p[i]].append(i)
 M=np.arange(1<<n,dtype=np.int64);pc=np.zeros(len(M),int);cov=np.zeros(len(M),dtype=np.int64)
 for i,neighbors in enumerate(adj):
  v=1<<i;ne=v|sum(1<<j for j in neighbors);take=(M&v)!=0;pc+=take;cov|=np.where(take,ne,0)
 valid=cov==(1<<n)-1;cost=int(pc[valid].min());dp=[]
 for i in range(n):
  desc=0
  for j in range(n):
   u=j
   while u>=0 and u!=i:u=p[u]
   if u==i:desc|=1<<j
  sub=(M&~desc)==0;take=(M&(1<<i))!=0;covered=(cov&(1<<i))!=0;others=desc&~(1<<i)
  allothers=(cov&others)==others
  A=sub&take&allothers;B=sub&~take&covered&allothers;C=sub&~take&~covered&allothers
  dp.append([int(pc[m].min()) if m.any() else None for m in [A,B,C]])
 return cost,int(valid.sum()),dp
def check(p,r,o):
 cost,k,dp=ref(p);assert r['cost']==o['cost']==cost and o['valid']==k and r['dp']==dp,(p,r,dp)
 S=set(r['chosen']);assert len(S)==cost
 for i,v in enumerate(p):assert i in S or v in S or any(p[u]==i for u in S)
if __name__=='__main__':
 rng=random.Random(640);cases=[[-1],[-1]+[0]*13,[-1]+list(range(13))]
 for _ in range(96):
  n=rng.randrange(1,15);q=[0]+rng.sample(range(1,n),n-1);p=[-1]*n
  for i in range(1,n):p[q[i]]=rng.choice(q[:i])
  cases.append(p)
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(p=>({r:M.solve(p),o:M.brute(p)}))))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for p,z in zip(cases,out):check(p,z['r'],z['o'])
 print('PASS 99 fresh trees, vectorized exhaustive global dominating sets and every rooted subtree A/B/C conditional state independent, exact witness')
