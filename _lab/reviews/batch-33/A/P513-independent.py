import sys,json,csv,math
from pathlib import Path
import numpy as np
import mpmath as mp
from common import candidate,sha
p=Path(sys.argv[1]).resolve();mp.mp.dps=50
def response(z,mu,f,d,r):
    # Physical full mass, stiffness, damping matrices. No analytic inversion or second-row normalization.
    K=np.array([[1+mu*f*f,-mu*f*f],[-mu*f*f,mu*f*f]])
    C=np.array([[2*z+2*mu*d*f,-2*mu*d*f],[-2*mu*d*f,2*mu*d*f]])
    M=np.diag([1,mu]);A=K-r*r*M+1j*r*C;v=np.linalg.solve(A,np.array([1,0],complex))
    return v,abs(1/complex(1-r*r,2*z*r))
def sweep(z,mu,f,d):
    r=.4+np.arange(601)*.002
    K=np.array([[1+mu*f*f,-mu*f*f],[-mu*f*f,mu*f*f]])
    C=np.array([[2*z+2*mu*d*f,-2*mu*d*f],[-2*mu*d*f,2*mu*d*f]])
    M=np.diag([1,mu]);A=K[None,:,:]-r[:,None,None]**2*M[None,:,:]+1j*r[:,None,None]*C[None,:,:]
    v=np.linalg.solve(A,np.broadcast_to([1,0],(601,2))[...,None]).squeeze(2);a=abs(v[:,0]);bare=np.abs(1/(1-r*r+2j*z*r))
    i=int(a.argmax())
    return dict(samples=a,v=v,peak=a[i],peakR=r[i],base=bare.max(),at1=a[300],bare=bare)
def high(z,mu,f,d,r):
    z,mu,f,d,r=map(lambda v:mp.mpf(str(v)),(z,mu,f,d,r))
    k=mu*f**2;c=2*mu*d*f;A=mp.matrix([[1+k-r*r+1j*r*(2*z+c),-k-1j*r*c],[-k-1j*r*c,k-mu*r*r+1j*r*c]])
    b=mp.lu_solve(A,mp.matrix([1,0]));return [complex(v) for v in b]
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text());R=raw['data'];assert len(R)==27
    assert [(r['z'],r['mu'],r['f'],r['d']) for r in R]==[(.05,m,f,d) for m in (.05,.1,.2) for f in (.8,1,1.2) for d in (0,.05,.15)]
    csvs=list(csv.DictReader((p/'evidence/summary.csv').open()));assert len(csvs)==27;worst=0
    for r,c in zip(R,csvs):
        a=sweep(r['z'],r['mu'],r['f'],r['d'])
        err=np.max(abs(np.array(r['samples'])-a['samples']));worst=max(worst,float(err));assert err<1e-10
        for k in ('peak','peakR','base','at1'):assert math.isclose(r[k],a[k],abs_tol=1e-10)
        for q in r['probes']:
            for j,k in enumerate(('x','y')):assert abs(complex(*q[k])-a['v'][q['i'],j])<1e-10
        assert r['maxRes']<1e-10
        assert all(float(c[k])==r[k] for k in c)
    cases=[(z,mu,f,d,r) for z,mu in ((.02,.02),(.2,.2)) for f in (.7,1.3) for d in (0,.3) for r in (0,f,2)]
    data=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>m.response(...x))))')
    for args,v in zip(cases,data):
        ref=high(*args)
        assert abs(complex(*v['x'])-ref[0])<1e-10 and abs(complex(*v['y'])-ref[1])<1e-10
        assert abs(v['p']-abs(ref[0]))<1e-10 and abs(v['secondary']-abs(ref[1]))<1e-10
    s=raw['summary'];assert s['count']==27 and s['improved']==sum(r['peak']<r['base']-1e-10 for r in R) and s['worse']==sum(r['peak']>r['base']+1e-10 for r in R)
    print('PASS',sha(p),'27×601 archive full complex physical matrices, 135 complex probes,24 extra 50-digit LU boundary cases, CSV/summary, max amplitude discrepancy',worst,'improved/worse/tie',s['improved'],s['worse'],s['tie'])
