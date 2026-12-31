import numpy as np,random,json,subprocess
def ref(p,w):
 n=len(w);M=np.arange(1<<n,dtype=np.int64);valid=np.ones(len(M),bool);weights=np.zeros(len(M),dtype=np.int64)
 for i in range(n):
  weights+=w[i]*((M>>i)&1)
  if p[i]>=0:valid&=~(((M>>i)&1).astype(bool)&((M>>p[i])&1).astype(bool))
 V=M[valid];W=weights[valid];inc=[];exc=[]
 for i in range(n):
  desc=0
  for j in range(n):
   u=j
   while u>=0 and u!=i:u=p[u]
   if u==i:desc|=1<<j
  sub=(V&~desc)==0;take=((V>>i)&1).astype(bool)
  inc.append(int(W[sub&take].max()));exc.append(int(W[sub&~take].max()))
 return int(W.max()),int(valid.sum()),inc,exc
if __name__=='__main__':
 rng=random.Random(424);cases=[]
 for _ in range(100):
  n=rng.randint(1,14);q=[0]+rng.sample(range(1,n),n-1);p=[-1]*n
  for i in range(1,n):p[q[i]]=rng.choice(q[:i])
  cases.append([p,[rng.randrange(-1000,1001)for _ in range(n)]])
 cases += [[[-1]+[0]*13,[-1]*14],[[-1]+list(range(13)),[1000]*14]]
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(([p,w])=>({r:m.solve(p,w),o:m.brute(p,w)}))))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for (p,w),z in zip(cases,rs):
  v,k,i,e=ref(p,w);r=z['r'];assert [v,k]==[z['o']['value'],z['o']['valid']]and r['value']==v and r['inc']==i and r['exc']==e
  s=set(r['chosen']);assert sum(w[i]for i in s)==v and not any(p[i]in s for i in s)
 print('PASS',len(cases),'fresh weighted trees via independent vectorized subset enumeration of all rooted subtree include/exclude states and full witness')
