import sys,json,math,csv,subprocess,heapq
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
def curve(P):
 P=np.asarray(P,float);return [Polynomial([P[0,j],3*(P[1,j]-P[0,j]),3*(P[2,j]-2*P[1,j]+P[0,j]),P[3,j]-3*P[2,j]+3*P[1,j]-P[0,j]])for j in range(2)]
def check(r):
 P=np.asarray(r['p'],float);Q=np.asarray(r['q'],float);C=curve(P);F=sum((f-q)**2 for f,q in zip(C,Q));der=F.deriv();ts=[0.,1.]
 if any(der.coef):
  ts += [min(1,max(0,v.real)) for v in der.roots() if abs(v.imag)<1e-5 and -1e-10<=v.real<=1+1e-10]
 d=lambda t:math.hypot(*(np.array([f(t)for f in C])-Q));true=min(d(t)for t in ts)
 if 'truth' in r:assert abs(true-r['truth']['d'])<1e-8
 for k in ['bounded','uniform']:assert abs(d(r[k]['t'])-r[k]['d'])<1e-10 and r[k]['d']>=true-1e-9
 assert abs(min(d(t)for t in np.linspace(0,1,65))-r['uniform']['d'])<1e-10 and r['uniform']['evals']==65
 # verify actual branch bound with Python heap priority, homogeneous convex de Casteljau point averaging.
 def lower(p):
  lo=p.min(0);hi=p.max(0);delta=np.maximum(0,np.maximum(lo-Q,Q-hi));return max(0,math.hypot(*delta)-1e-12)
 def split(p):
  a=(p[1:]+p[:-1])/2;b=(a[1:]+a[:-1])/2;c=(b[0]+b[1])/2
  return np.array([p[0],a[0],b[0],c]),np.array([c,b[1],a[2],p[3]])
 best=min(math.hypot(*(P[0]-Q)),math.hypot(*(P[3]-Q)));h=[(lower(P),0.,1.,P)];splits=0;gap=math.inf
 while h:
  lb,a,b,q=h[0];gap=max(0,best-lb)
  if gap<=1e-4 or splits>=100000:break
  heapq.heappop(h);L,R=split(q);mid=(a+b)/2;best=min(best,math.hypot(*(L[-1]-Q)));splits+=1
  for pp,U,V in [(L,a,mid),(R,mid,b)]:
   l=lower(pp)
   if l<=best:heapq.heappush(h,(l,U,V,pp))
 if not h:gap=0
 z=r['bounded'];assert abs(z['d']-best)<1e-10 and abs(z['gap']-gap)<1e-10
 assert z['splits']==splits and z['evals']==splits+2 and z['bounds']==splits*2+1
 assert z['converged']==(z['gap']<=1e-4) and z['d']-true<=z['gap']+1e-8
for r in rows:check(r)
assert len(rows)==36
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),rows):
 assert a['shape']==r['shape'] and float(a['qx'])==r['q'][0] and float(a['qy'])==r['q'][1]
 for k,v in [('uniformD',r['uniform']['d']),('boundedD',r['bounded']['d']),('truthD',r['truth']['d']),('uniformEvals',r['uniform']['evals']),('boundedEvals',r['bounded']['evals']),('bounds',r['bounded']['bounds']),('splits',r['bounded']['splits']),('gap',r['bounded']['gap'])]:assert abs(float(a[k])-v)<5.1e-11
 assert a['converged']==str(r['bounded']['converged']).lower()
cases=[dict(p=[[0,0],[0,0],[0,0],[0,0]],q=[0,0]),dict(p=[[0,0],[1,2],[2,4],[3,6]],q=[1,2]),dict(p=[[0,0],[5,0],[-5,0],[0,0]],q=[2,0]),dict(p=[[0,0],[5,5],[-5,5],[0,0]],q=[0,3]),dict(p=[[0,0],[0,0],[5,5],[5,5]],q=[2,1])]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./core');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(z=>({...z,uniform:M.uniform(z.p,z.q),bounded:M.bounded(z.p,z.q)}))))",json.dumps(cases)],cwd=p))
for r in data:check(r)
print(len(rows),'raw+',len(data),'edge; independent power polynomial stationary roots, Python heap AABB bounds/actual counts, distance gap and CSV PASS')
