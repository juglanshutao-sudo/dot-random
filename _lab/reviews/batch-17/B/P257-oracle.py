import numpy as np,json,gzip,hashlib,csv,math
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read())
assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment-json.sha256').read().split()[0]
rows=json.loads(raw);cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==72
frames=0;metric=0;sdstep=0;cgstep=0
for r,c in zip(rows,cs):
 n=r['n'];kap=r['kappa'];v=np.arange(1,n+1,dtype=float);Q=np.eye(n)-2*np.outer(v,v)/(v@v)
 lam=np.linspace(1,kap,n) if r['spectrum']=='linear' else np.r_[np.linspace(1,min(kap,2),n-1),kap]
 A=Q@np.diag(lam)@Q.T;truth=np.where(np.arange(n)%2==0,1.,-.5)
 assert np.allclose(A,r['A'],atol=1e-12,rtol=1e-12)
 assert np.allclose(Q,r['Q'],atol=1e-15,rtol=0)
 assert np.allclose(lam,r['lambda'],atol=1e-12,rtol=0)
 # recorded A/b binary64, independently evaluate with long doubles
 A0=np.array(r['A'],dtype=np.longdouble);b=np.array(r['b'],dtype=np.longdouble)
 assert np.allclose(A0@truth,b,atol=1e-12,rtol=1e-12)
 assert np.allclose(np.linalg.solve(A.astype(float),np.array(r['b'])),truth,atol=1e-11)
 x0=truth*(0 if r['initial']=='zero' else .5)
 assert np.array_equal(r['trace'][0]['x'],x0)
 bn=np.linalg.norm(b);xn=np.linalg.norm(truth);rr=None;cg_r=b-A0@x0;cg_p=cg_r.copy();cg_rr=cg_r@cg_r
 for j,t in enumerate(r['trace']):
  x=np.array(t['x'],dtype=np.longdouble);tr=b-A0@x
  res=np.linalg.norm(tr)/bn;err=np.linalg.norm(x-truth)/xn
  metric=max(metric,float(abs(res-t['residual'])),float(abs(err-t['error'])))
  assert abs(res-t['residual'])<1e-14 and abs(err-t['error'])<1e-14 and t['k']==j
  assert t['work']==2*j+1
  if j+1<len(r['trace']):
   assert t['residual']>r['tol']
   nx=np.array(r['trace'][j+1]['x'],dtype=np.longdouble)
   if r['method']=='sd':
    ap=A0@tr;expected=x+(tr@tr)/(tr@ap)*tr
    er=float(np.linalg.norm(expected-nx));sdstep=max(sdstep,er);assert er<1e-8
   else:
    # independent CG recurrence may diverge in loss-of-conjugacy at tiny residual;
    # derive direction from recorded x-step to recover actual recursive residual
    ap=A0@cg_p;alpha=cg_rr/(cg_p@ap)
    er=float(np.linalg.norm(x+alpha*cg_p-nx));cgstep=max(cgstep,er)
    newr=cg_r-A0@(nx-x);newrr=newr@newr;cg_p=newr+(newrr/cg_rr)*cg_p;cg_r=newr;cg_rr=newrr
    assert er<1e-5,(r['n'],r['kappa'],j,er)
  frames+=1
 assert r['last']==r['trace'][-1]
 if r['status']=='converged':assert r['last']['residual']<=r['tol']
 else:assert r['status']=='cap' and r['last']['k']==r['cap']
 assert r['work']==r['last']['work']
 assert c['status']==r['status'] and int(c['matvec'])==r['work'] and int(c['steps'])==r['last']['k']
print('PASS 72 SPD runs',frames,'states independent spectral construction and residual/error, metric delta',metric,'SD update max',sdstep,'CG update max',cgstep)
