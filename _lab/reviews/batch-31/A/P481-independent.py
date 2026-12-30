import sys,json,csv,math
from pathlib import Path
import mpmath as mp
from common import candidate,sha
p=Path(sys.argv[1]).resolve();mp.mp.dps=65
def oracle(r,z,sigma):
    R,Z,S=map(lambda x:mp.mpf(str(x)),(r,z,sigma));q=Z/R;eps=mp.mpf('8.8541878128e-12')
    # Direct antiderivative at high precision, independently cross-check radial integral in transformed coordinate.
    exact=1-q/mp.sqrt(1+q*q)
    # u=sqrt(q^2+rho^2), transformed annular integral ∫ q/u² du.
    integ=mp.quad(lambda u:q/u**2,[q,mp.sqrt(1+q*q)])
    assert abs(exact-integ)<mp.mpf('1e-50')
    E0=S*mp.mpf('1e-9')/(2*eps);Q=mp.pi*(R/100)**2*S*mp.mpf('1e-9')
    Epoint=Q/(4*mp.pi*eps*(Z/100)**2)
    return {k:float(v) for k,v in dict(q=q,exact=exact,plane=1,point=Epoint/E0,ep=abs(1/exact-1),ec=abs(Epoint/(exact*E0)-1),E0=E0,Q=Q,Ex=E0*exact,Ep=E0,Epoint=Epoint).items()}
def check(r):
    a=oracle(r['r'],r['z'],r['sigma'])
    for k,v in a.items():
        if k in ('ep','ec'):assert math.isclose(v,r[k],rel_tol=5e-11,abs_tol=1e-14),(r,k,v)
        else:assert math.isclose(v,r[k],rel_tol=2e-13,abs_tol=0),(r,k,v)
    return a
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text());rows=raw['data'];assert len(rows)==28
    expected=[(r,z,10) for r in (.1,1,10,100) for z in (.001,.01,.1,1,10,100,1000)]
    assert [(r['r'],r['z'],r['sigma']) for r in rows]==expected
    a=[check(r) for r in rows]
    csvdata=list(csv.DictReader((p/'evidence/summary.csv').open()));assert len(csvdata)==28
    for r,c in zip(rows,csvdata):
        exp=dict(R_cm=r['r'],z_cm=r['z'],q=r['q'],exact_norm=r['exact'],plane_relerr=r['ep'],point_relerr=r['ec'])
        assert all(float(c[k])==v for k,v in exp.items())
    extra=[(r,z,s) for r,z in [(100,.001),(.1,1000),(100,1000),(.1,.001),(1,1/math.sqrt(2)),(1,.0499),(1,3.9)] for s in (1,1000)]
    data=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>m.solve(...x))))')
    for r in data:check(r)
    computed=dict(cases=28,planeWithin5pct=sum(r['ep']<=.05 for r in rows),pointWithin5pct=sum(r['ec']<=.05 for r in rows),planeBetter=sum(r['ep']<r['ec'] for r in rows),pointBetter=sum(r['ec']<r['ep'] for r in rows),ties=sum(r['ep']==r['ec'] for r in rows),near=min(rows,key=lambda r:r['q']),far=max(rows,key=lambda r:r['q']))
    assert raw['summary']==computed
    print('PASS',sha(p),'28 archived plus14 boundary cases, transformed annular quadrature and direct high precision field/units/SI values/relative errors, CSV summary', {k:v for k,v in computed.items() if k not in ('near','far')})
