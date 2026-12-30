import sys,json,csv,math,collections
from pathlib import Path
from scipy.integrate import quad
import numpy as np
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def curves(d,n,x):
    # Independent numerical integration of cosine coefficients on the pulse support;
    # Fejer is arithmetic mean of all actual partial sums, not preweighted coefficients.
    c=np.array([2*quad(lambda t:math.cos(2*math.pi*k*t),-d/2,d/2,epsabs=1e-13,epsrel=1e-13,limit=200)[0] for k in range(1,n+1)])
    x=np.atleast_1d(x);P=np.cumsum(np.cos(2*np.pi*x[:,None]*np.arange(1,n+1))*c[None,:],axis=1)+d
    P=np.column_stack((np.full(len(x),d),P))
    return P[:,-1],np.mean(P,axis=1)
def stats(d,n):
    x=(np.arange(2048)+.5)/2048-.5
    z=np.abs(x)-d/2;y=np.where(np.abs(z)<1e-12,.5,np.where(z<0,1,0));near=np.abs(z)<=.05
    s,f=curves(d,n,x);rows=[]
    for a in (s,f):
        e=np.abs(a-y);lo=float(np.min(a));hi=float(np.max(a))
        rows.append(dict(min=lo,max=hi,near=float(np.mean(e[near])),far=float(np.mean(e[~near])),overshoot=max(0,hi-1,-lo)))
    probes=[dict(x=float(x[i]),y=float(y[i]),s=float(s[i]),f=float(f[i])) for i in range(0,2048,257)]
    return dict(d=d,n=n,nearCount=int(near.sum()),farCount=int((~near).sum()),rows=rows,probes=probes)
def verify(r):
    z=stats(r['d'],r['n']);assert r['nearCount']==z['nearCount'] and r['farCount']==z['farCount']
    for key in ('rows','probes'):
        for a,b in zip(r[key],z[key]):
            assert all(abs(a[k]-v)<5e-12 for k,v in b.items()),(r['d'],r['n'],a,b)
    return z
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text());rows=raw['data'];assert len(rows)==30
    expected=[(d,n) for d in (.1,.25,.5,.75,.9) for n in (1,4,8,16,64,128)]
    assert [(r['d'],r['n']) for r in rows]==expected
    checked=[verify(r) for r in rows]
    csvdata=list(csv.DictReader((p/'evidence/summary.csv').open()));assert len(csvdata)==30
    for r,c in zip(rows,csvdata):
        exp=dict(d=r['d'],N=r['n'],nearCount=r['nearCount'],farCount=r['farCount'],partialNear=r['rows'][0]['near'],fejerNear=r['rows'][1]['near'],partialFar=r['rows'][0]['far'],fejerFar=r['rows'][1]['far'],partialOvershoot=r['rows'][0]['overshoot'],fejerOvershoot=r['rows'][1]['overshoot'])
        assert all(float(c[k])==v for k,v in exp.items())
    extra=[(.100001,2),(.899999,127),(.123456,16),(.51,128),(.499999999,1),(.3164,97)]
    actual=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>m.stats(...x))))')
    for r in actual:verify(r)
    summary={}
    for k in ('near','far','overshoot'):
        a=[r['rows'][0][k]-r['rows'][1][k] for r in checked];summary[k]=dict(partialBetter=sum(x<-1e-12 for x in a),fejerBetter=sum(x>1e-12 for x in a),ties=sum(abs(x)<=1e-12 for x in a))
    computed=dict(samples=30,**summary,maxPartial=max(r['rows'][0]['overshoot'] for r in rows),maxFejer=max(r['rows'][1]['overshoot'] for r in rows))
    assert raw['summary']==computed
    print('PASS',sha(p),'30 archive plus 6 extra, numerical coefficient quadrature and actual Cesaro partial means, 2048-point rows and probes, CSV and summary',computed)
