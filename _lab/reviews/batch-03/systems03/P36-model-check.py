import os, json, random, math, subprocess, hashlib, sys
from pathlib import Path
import numpy as np
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path.cwd()
def e(id,t,f,to,v): return dict(id=id,type=t,from_=f,to=to,value=v) # standardized below
def branch(id,t,f,to,v): return {'id':id,'type':t,'from':f,'to':to,'value':v}
b=branch
cases=[
 [b('V1','V','a','0',10),b('R1','R','a','0',5.)],
 [b('R1','R','a','0',4.),b('I1','I','0','a',2.)],
 [b('R1','R','a','b',4.),b('V1','V','b','0',7.),b('R2','R','a','0',2.),b('I1','I','0','a',1.)],
 [b('V1','V','a','0',10),b('V2','V','a','b',-3),b('R1','R','a','b',4.),b('R2','R','b','0',5.)],
 [b('R1','R','a','0',1.),b('I1','I','a','0',-1.),b('I2','I','a','0',1.)],
 [b('R1','R','a','0',.001),b('R2','R','a','b',1e6),b('V1','V','b','0',10000.)]]
R=random.Random(24367)
# Mix passive branches, current branches, and independent ideal-V constraints without cycles.
for j in range(250):
 n=R.randint(2,8);names=['0']+[chr(97+x) for x in range(n-1)]
 es=[]
 for k in range(1,n):
  t=R.choice(['R','R','V']);parent=names[R.randrange(k)]
  f,to=names[k],parent
  if R.random()<.5:f,to=to,f
  val=10**R.uniform(-1,2) if t=='R' else R.randint(-20,20)
  es.append(b('E'+str(len(es)),t,f,to,val))
 for k in range(R.randint(1,10)):
  f,to=R.sample(names,2);t=R.choice(['R','I']);v=10**R.uniform(-1,2) if t=='R' else R.uniform(-3,3)
  es.append(b('E'+str(len(es)),t,f,to,v))
 cases.append(es)
script="const M=require(process.argv[1]);let s='';process.stdin.on('data',c=>s+=c);process.stdin.on('end',()=>console.log(JSON.stringify(JSON.parse(s).map(e=>{try{return M.solve(e)}catch(x){return {error:x.message}}}))));"
out=json.loads(subprocess.check_output(['node','-e',script,str(root/'model.js')],input=json.dumps(cases),text=True))
def maybe_close(a,b): return math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-7)
errs=[]
for i,(es,r) in enumerate(zip(cases,out)):
 assert 'error' not in r,(i,r)
 ns=sorted(set(v for e in es for v in (e['from'],e['to']))-{'0'})
 idx={name:i for i,name in enumerate(ns)};n=len(ns);m=len(es);A=np.zeros((n+m,n+m));z=np.zeros(n+m)
 for j,e in enumerate(es):
  f,t,typ,v=e['from'],e['to'],e['type'],e['value']
  for nd,sign in [(f,+1),(t,-1)]:
   if nd!='0':
    A[idx[nd],n+j]+=sign
    if typ!='I': A[n+j,idx[nd]]+=sign
  if typ=='I': A[n+j,n+j]=1;z[n+j]=v
  elif typ=='R':A[n+j,n+j]=-v
  else:z[n+j]=v
 x=np.linalg.solve(A,z)
 for name,j in idx.items():
  if not maybe_close(x[j],r['voltages'][name]):errs.append((i,'voltage',name,x[j],r['voltages'][name]))
 for j,v in enumerate(x[n:]):
  if not maybe_close(v,r['branches'][j]['i']):errs.append((i,'current',j,v,r['branches'][j]['i']))
 assert r['maxResidual']<max(1e-7,1e-8*max(abs(v) for v in x[n:])),(i,r)
 assert abs(r['totalPower'])<max(1e-7,1e-8*r['absPower']),(i,r)
assert not errs,errs[:5]
print('256 branch-variable KCL/constitutive solves pass; node V/branch I cross-check, KCL, power balance')
assert out[0]['voltages']['a']==10 and out[0]['branches'][0]['i']==-2 and out[0]['branches'][1]['power']==20
assert out[1]['voltages']['a']==8
print('hand checks V1=10V, R1=5Ω -> I_R=2A, P_R=20W, I_V=-2A; R1=4Ω and 2A injected -> Va=8V')
bad=[
 [b('I1','I','a','0',1.)],
 [b('R1','R','a','b',1.)],
 [b('R1','R','a','0',1.),b('V1','V','a','0',1.),b('V2','V','a','0',2.)],
 [b('R1','R','a','0',1.),b('V1','V','a','0',1.),b('V2','V','a','0',1.)],
 [b('R1','R','a','0',0)],
 [b('R1','R','a','0',1.),b('R1','R','a','0',2.)],
 [b('I1','I','0','0',1.)],
 [b('R1','R','constructor','0',100)]
]
z=json.loads(subprocess.check_output(['node','-e',script,str(root/'model.js')],input=json.dumps(bad),text=True))
assert all('error' in r for r in z),z
print('8 invalid/floating/redundant/conflicting constraints rejected')
