import numpy as np,random,json,subprocess,itertools
rng=random.Random(320);cases=[]
for _ in range(125):cases.append([rng.choice([0,.2,.8,.99]),rng.choice([0,.2,.5,1]),rng.choice([-1,-.3,-.01,0]),rng.randrange(0,101)])
cases += [[.99,1,-1,2000],[.99,0,0,2000],[0,1,0,0]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.solve(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
maxerr=0
for (g,slip,step,n),r in zip(cases,out):
 # independent action transition matrices and reward vectors
 P=np.zeros((4,6,6));R=np.zeros((4,6))
 for a in range(4):
  for s in [0,1,3,4]:
   for act,p in [(a,1-slip),((a+1)%4,slip/2),((a-1)%4,slip/2)]:
    dy,dx=[(-1,0),(0,1),(1,0),(0,-1)][act];y,x=divmod(s,3)
    u=(y+dy)*3+x+dx if 0<=y+dy<2 and 0<=x+dx<3 else s
    P[a,s,u]+=p;R[a,s]+=p*(1 if u==2 else -1 if u==5 else step)
 def iteration(V):
  q=R+g*np.einsum('asj,j->as',P,V);return q,np.max(q,axis=0)
 V=np.zeros(6);tr=[]
 for _ in range(n):
  q,T=iteration(V);tr.append(np.max(abs(T-V)));V=T
 q,T=iteration(V);res=np.max(abs(T-V))
 assert np.allclose(r['values'],V,rtol=0,atol=1e-12)
 assert np.allclose(r['trace'],tr,rtol=0,atol=1e-12) and abs(r['residual']-res)<1e-12 and abs(r['bound']-res/(1-g))<1e-10
 for s,a in enumerate(r['policy']):
  if s in (2,5):assert a==-1
  else:assert abs(q[a,s]-T[s])<1e-12
 # independent policy enumeration solves exact linear systems and checks bound
 best=np.full(6,-np.inf)
 for actions in itertools.product(range(4),repeat=4):
  pp=np.zeros((6,6));rr=np.zeros(6)
  for s,a in zip([0,1,3,4],actions):pp[s]=P[a,s];rr[s]=R[a,s]
  W=np.linalg.solve(np.eye(6)-g*pp,rr);best=np.maximum(best,W)
 assert np.max(abs(best-r['values']))<=r['bound']+1e-10
 maxerr=max(maxerr,float(np.max(abs(V-r['values']))))
print('PASS 128 independent MDP transition matrices / every Bellman trace and optimal-policy enumeration 256 policies per case, max iteration diff',maxerr)
