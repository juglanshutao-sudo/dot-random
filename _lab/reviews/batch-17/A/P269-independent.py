import sys,json,gzip,hashlib,subprocess,math,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
def closed(kind,initial,t):
 a=np.array(initial);mass=sum(a)
 if kind=='periodic':
  current=a if t%2==0 else a[::-1];avg=((t//2+1)*a+((t+1)//2)*a[::-1])/(t+1);target=np.array([.5,.5])
 elif kind=='ergodic':
  stationary=np.array([.6,.4])*mass;target=np.array([.6,.4]);current=stationary+(a-stationary)*.5**t;avg=stationary+(a-stationary)*(2-.5**t)/(t+1)
 else:
  target=np.array([0,a[1]+.4*a[0],a[2]+.6*a[0]]);delta=a-target;current=target+delta*.5**t;avg=target+delta*(2-.5**t)/(t+1)
 return current,avg,target
def verify(r,kind,steps):
 P=np.array(r['P']);a=r['start'];target=np.array(r['target']);assert len(r['rows'])==steps+1
 assert np.max(abs(P.sum(axis=1)-1))<1e-15 and np.max(abs(target@P-target))<1e-15
 mx=0.
 for t,z in enumerate(r['rows']):
  x,avg,T=closed(kind,a,t);assert z['t']==t and np.max(abs(T-target))<1e-15
  d=max(np.max(abs(x-z['p'])),np.max(abs(avg-z['avg'])));mx=max(mx,float(d));assert d<1e-12
  assert abs(np.sum(abs(x-target))/2-z['error'])<1e-12 and abs(np.sum(abs(avg-target))/2-z['avgError'])<1e-12
  if t in (0,1,9,steps):assert np.max(abs(np.asarray(a)@np.linalg.matrix_power(P,t)-x))<1e-12
 return mx
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().split()[0];archive=json.loads(raw);assert len(archive)==99
cases=[[k,a,n] for k,starts in [('ergodic',[[0,1],[1,0],[.6,.4],[.5,.5]]),('periodic',[[0,1],[1,0],[.6,.4],[.5,.5]]),('reducible',[[1,0,0],[0,1,0],[0,0,1],[.2,.3,.5]])] for a in starts for n in [0,1,999,1000]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
mx=0.;points=0
for r in archive:mx=max(mx,verify(r,r['type'],r['steps']));points+=len(r['rows'])
for (k,a,n),r in zip(cases,out):mx=max(mx,verify(r,k,n));points+=len(r['rows'])
print('99 archived +',len(cases),'boundary traces;',points,'states, closed form geometric series/Cesaro, matrix powers and stationary TVs; max delta',mx)
