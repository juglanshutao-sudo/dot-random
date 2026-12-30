import json,random,subprocess,numpy as np
def ref(n,edges,root):
 D=np.full((n,n),10**5);np.fill_diagonal(D,0)
 for u,v in edges:D[u,v]=D[v,u]=1
 for k in range(n):D=np.minimum(D,D[:,k,None]+D[None,k,:])
 ans=D.sum(axis=1).tolist();parent=[];size=[];down=[]
 for i in range(n):
  p=-1 if i==root else next(v for v in range(n)if D[i,v]==1 and D[root,v]+1==D[root,i]);parent.append(p)
  descendants=D[root,i]+D[i]==D[root];size.append(int(descendants.sum()));down.append(int(D[i,descendants].sum()))
 return dict(ans=ans,parent=parent,size=size,down=down,bfs=ans,min=min(ans),best=[i for i,x in enumerate(ans)if x==min(ans)])
if __name__=='__main__':
 rng=random.Random(608);cases=[]
 for _ in range(110):
  n=rng.randint(1,40);v=[0]+rng.sample(range(1,n),n-1);a=[[rng.choice(v[:i]),v[i]]for i in range(1,n)];rng.shuffle(a);cases.append([n,a,rng.randrange(n)])
 js="const fs=require('fs'),m=require('./model.js');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0)).map(c=>m.solve(...c))))"
 rs=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,capture_output=True,check=True).stdout)
 for c,z in zip(cases,rs):assert z==ref(*c)
 print('PASS',len(cases),'fresh trees via Floyd-Warshall and geodesic descendant criterion, all distances, rooted subtree/down and parent')
