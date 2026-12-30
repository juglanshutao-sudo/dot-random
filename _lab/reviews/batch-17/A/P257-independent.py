import sys,json,gzip,hashlib,csv,subprocess,math,itertools
from pathlib import Path
import numpy as np
p=Path(sys.argv[1])
def dot(a,b):
 s=0.
 for x,y in zip(a,b):s+=x*y
 return s
def mul(A,x):return [dot(row,x) for row in A]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def verify(q):
 n=q['n'];k=q['kappa'];s=q['spectrum'];init=q['initial'];method=q['method'];tol=q['tol'];cap=q['cap']
 v=np.arange(1.,n+1);Q=np.eye(n)-2*np.outer(v,v)/(v@v)
 lam=np.linspace(1,k,n) if s=='linear' else np.r_[np.linspace(1,min(2,k),n-1) if n>2 else [1],k]
 A=np.asarray(q['A']);b=np.array(q['b']);truth=np.array(q['truth']);assert np.max(abs(Q-q['Q']))<1e-14 and np.max(abs((Q*lam)@Q.T-A))<1e-10
 assert np.max(abs(np.linalg.eigvalsh(A)-lam))<1e-9 and np.max(abs(np.linalg.solve(A,b)-truth))<2e-10
 x=list(truth*(0 if init=='zero' else .5 if init=='warm' else 1));AA=q['A'];B=q['b'];r=sub(B,mul(AA,x));d=r[:];rr=dot(r,r);work=1;mx=0
 tr=q['trace'];bn=np.linalg.norm(b);tn=np.linalg.norm(truth)
 for i,t in enumerate(tr):
  assert t['k']==i and t['work']==work and np.max(abs(np.array(x)-t['x']))<1e-12
  xx=np.array(t['x']);g=np.linalg.norm(b-A@xx)/bn;e=np.linalg.norm(xx-truth)/tn;mx=max(mx,abs(g-t['residual']));assert abs(g-t['residual'])<1e-12 and abs(e-t['error'])<1e-12
  truer=sub(B,mul(AA,x)) if i else r
  if i==len(tr)-1:
   if q['status']=='converged':assert t['residual']<=tol
   elif q['status']=='cap':assert i==cap and t['residual']>tol
   else:
    assert q['status'] in ('stalled','breakdown') and t['residual']>tol
   break
  assert t['residual']>tol
  if method=='sd':r=truer;d=truer[:];rr=dot(r,r)
  Ad=mul(AA,d);alpha=rr/dot(d,Ad);x=[u+alpha*z for u,z in zip(x,d)]
  if method=='cg':
   nr=[u-alpha*z for u,z in zip(r,Ad)];beta=dot(nr,nr)/rr
   d=[u+beta*z for u,z in zip(nr,d)];r=nr;rr=dot(nr,nr)
  work+=2
 assert q['last']==tr[-1] and q['work']==tr[-1]['work']+(q['status'] in ('stalled','breakdown'))
 return mx
raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment-json.sha256').read_text().split()[0]
archive=json.loads(raw);assert len(archive)==72
rows=list(csv.DictReader(open(p/'evidence/experiment.csv')));assert len(rows)==72
cases=[[n,k,s,i,m,cap,tol] for n,k,s,i,m in itertools.product([2,24],[1,10000],['linear','cluster'],['exact','zero','warm'],['sd','cg']) for cap,tol in [(1,1e-14),(200,1e-14)]]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(a=>M.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True,input=json.dumps(cases)))
mx=0.;points=0
for a in archive+out:mx=max(mx,verify(a));points+=len(a['trace'])
for r,q in zip(rows,archive):
 assert r['status']==q['status'] and int(r['steps'])==q['last']['k'] and int(r['matvec'])==q['work']
 for k in ['residual','error']:assert float(r[k])==q['last'][k]
print('72 archived +',len(cases),'boundary trajectories;',points,'states, SPD eig/solve, true residual and recurrence replay; max residual diff',mx)
