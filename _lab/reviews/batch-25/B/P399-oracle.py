import random,json,subprocess,math
r=random.Random(75);Q=[[1,[[0,0,-1]]],[1,[]],[32,[[i,i+1,-1000000] for i in range(31)]]]
for j in range(160):
 n=r.randrange(1,24);h=[r.randint(-50,50) for k in range(n)];e=[]
 for u in range(n):
  for v in range(n):
   if r.random()<.16:e.append([u,v,r.randint(-5,10) if j%3==0 else r.randint(0,15)+h[v]-h[u]])
 Q.append([n,e])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.solve(...x))))"],input=json.dumps(Q).encode()))
neg=0;paths=0
for (n,e),z in zip(Q,R):
 d=[[math.inf]*n for i in range(n)];edges={(u,v):w for u,v,w in e}
 for i in range(n):d[i][i]=0
 for u,v,w in e:d[u][v]=min(d[u][v],w)
 for k in range(n):
  for i in range(n):
   for j in range(n):d[i][j]=min(d[i][j],d[i][k]+d[k][j])
 ok=all(d[i][i]>=0 for i in range(n));assert z['ok']==ok
 if not ok:neg+=1;continue
 assert z['dist']==[[None if x==math.inf else x for x in row] for row in d]
 assert all(w>=0 and w==edges[(u,v)]+z['h'][u]-z['h'][v] for u,v,w in z['reweighted'])
 for i in range(n):
  for j in range(n):
   p=z['paths'][i][j]
   if p is None:assert d[i][j]==math.inf
   else:
    assert p[0]==i and p[-1]==j and sum(edges[u,v] for u,v in zip(p,p[1:]))==d[i][j];paths+=1
print('PASS 163 independent Floyd-Warshall all-pairs graphs',neg,'negative cycles and',paths,'valid path certificates, max magnitude chain')
