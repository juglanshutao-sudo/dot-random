import json,random,itertools,subprocess,math
import numpy as np
from scipy.optimize import linprog
rng=random.Random(479);cs=[]
for i in range(100):
 n=rng.randrange(2,5);E=[[a,b,rng.randrange(4),rng.randrange(8)]for a,b in itertools.combinations(range(1,n+1),2)if rng.random()<.8]
 cs.append([n,E,rng.randrange(0,8)])
for i in range(40):
 n=rng.randrange(5,9);E=[[a,b,rng.randrange(10),rng.randrange(31)]for a,b in itertools.combinations(range(1,n+1),2)if rng.random()<.75]
 cs.append([n,E,rng.randrange(21)])
cs += [[6,[[1,2,1,0],[1,3,1,0],[2,4,1,1],[2,5,1,3],[3,4,1,2],[3,5,1,30],[4,6,1,0],[5,6,1,0]],2],[8,[[a,b,9,0]for a,b in itertools.combinations(range(1,9),2)],20],[2,[],20]]
bad=[[3,[[2,1,1,0]],1],[2,[[1,2,10,0]],2],[2,[[1,2,1,-1]],1],[2,[[1,2,1,0],[1,2,1,1]],1],[2,[[1,2,1,0]],21]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.solve(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs+bad).encode()))
def witness(n,E,f):
 bal=[0]*(n+1);cost=0
 for (u,v,cap,c),x in zip(E,f):
  assert 0<=x<=cap and int(x)==x
  bal[u]-=x;bal[v]+=x;cost+=x*c
 assert not any(bal[2:n]) and -bal[1]==bal[n]
 return bal[n],cost
def exact_brute(n,E,target):
 b=(-1,math.inf)
 for f in itertools.product(*(range(e[2]+1)for e in E)):
  bal=[0]*(n+1)
  for (u,v,c,w),x in zip(E,f):bal[u]-=x;bal[v]+=x
  if any(bal[2:n]) or bal[n]>target:continue
  sent=bal[n];cost=sum(e[3]*x for e,x in zip(E,f))
  if sent>b[0] or sent==b[0] and cost<b[1]:b=(sent,cost)
 return b
def exact_lp(n,E,target):
 if not E:return (0,0)
 M=np.zeros((n,len(E)+1))
 for i,(u,v,c,w)in enumerate(E):M[u-1,i]=-1;M[v-1,i]=1
 M[0,-1]=1;M[-1,-1]=-1 # flow variable
 bounds=[(0,c)for u,v,c,w in E]+[(0,target)]
 c=[0]*len(E)+[-1];r=linprog(c,A_eq=M,b_eq=np.zeros(n),bounds=bounds,method='highs')
 assert r.success and abs(round(r.x[-1])-r.x[-1])<1e-7
 sent=round(r.x[-1]);bounds[-1]=(sent,sent)
 r=linprog([e[3]for e in E]+[0],A_eq=M,b_eq=np.zeros(n),bounds=bounds,method='highs')
 assert r.success and abs(round(r.fun)-r.fun)<1e-6
 return sent,round(r.fun)
def shortest(n,res):
 adj={u:[]for u in range(1,n+1)}
 for u,v,cap,cost,i,rev in res:adj[u].append((v,cost))
 best=math.inf
 def dfs(u,seen,cost):
  nonlocal best
  if u==n:best=min(best,cost);return
  for v,w in adj[u]:
   if v not in seen:dfs(v,seen|{v},cost+w)
 dfs(1,{1},0);return best
reverse=0
for (n,E,target),r in zip(cs,out):
 assert 'error' not in r,r
 expected=exact_brute(n,E,target)if n<=4 else exact_lp(n,E,target)
 assert (r['sent'],r['cost'])==expected==witness(n,E,r['flow']) and r['fulfilled']==(r['sent']==target)
 f=[0]*len(E);sent=cost=0
 for step in r['steps']:
  res=[]
  for i,(u,v,cap,c) in enumerate(E):
   if f[i]<cap:res.append((u,v,cap-f[i],c,i,False))
   if f[i]>0:res.append((v,u,f[i],-c,i,True))
  assert shortest(n,res)==step['pathCost']
  path=step['path'];seen=[1]
  for a in path:
   t=tuple(a[k]for k in ('u','v','cap','cost','i','reverse'));assert t in res and a['u']==seen[-1] and a['v']not in seen
   seen.append(a['v'])
  assert seen[-1]==n and step['pathCost']==sum(a['cost']for a in path)
  ds=min([target-sent]+[a['cap']for a in path]);assert ds==step['delta']
  for a in path:
   f[a['i']]+=ds*(-1 if a['reverse']else 1);reverse+=a['reverse']
  sent+=ds;cost+=ds*step['pathCost']
  assert [sent,cost,f]==[step['sent'],step['cost'],step['flow']] and witness(n,E,f)==(sent,cost)
 assert f==r['flow']
for r in out[len(cs):]:assert 'error' in r,r
print('PASS',len(cs),'DAG flow instances, independent bounded brute edge flow or LP optimum; every residual augmentation checked by simple-path enumeration and exact conservation,',reverse,'reverse arcs, 5 invalid cases')
