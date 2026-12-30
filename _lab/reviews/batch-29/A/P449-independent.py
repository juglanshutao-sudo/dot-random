import sys,json,csv,math
import mpmath as mp
from pathlib import Path
from common import candidate,sha
mp.mp.dps=60
p=Path(sys.argv[1]).resolve()
def oracle(n1,n2,theta):
    n1,n2,t=map(lambda x:mp.mpf(str(x)),(n1,n2,theta))
    a=t*mp.pi/180; sin2=n1/n2*mp.sin(a);c1=mp.cos(a)
    r0=float(((n1-n2)/(n1+n2))**2)
    if n1==n2:return dict(Rs=0.,Rp=0.,Ts=1.,Tp=1.,tt=float(t),R0=0.,critical=None,brew=None,state='同介质')
    brew=float(mp.atan(n2/n1)*180/mp.pi)
    crit=float(mp.asin(n2/n1)*180/mp.pi) if n1>n2 else None
    c2=mp.sqrt(1-sin2**2)
    if sin2>=1:return dict(Rs=1.,Rp=1.,Ts=0.,Tp=0.,tt=None,R0=r0,critical=crit,brew=brew,state='全反射')
    # Tangential-wave admittance E,H continuity. Complex amplitude and power flux.
    out={}
    for pol in ('s','p'):
        Y1=n1*c1 if pol=='s' else n1/c1
        Y2=n2*c2 if pol=='s' else n2/c2
        reflection=(Y1-Y2)/(Y1+Y2);transmission=1+reflection
        out['R'+pol]=float(abs(reflection)**2)
        out['T'+pol]=float(abs(transmission)**2*mp.re(Y2)/Y1)
    return dict(**out,tt=float(mp.asin(sin2)*180/mp.pi),R0=r0,critical=crit,brew=brew,state='透射')
def check(r):
    a=oracle(r['n1'],r['n2'],r['t'])
    near=a['critical'] is not None and abs(r['t']-a['critical'])<1e-12
    tol=1e-6 if near else 2e-10
    for k in ('Rs','Rp','Ts','Tp','R0'):
        assert abs(a[k]-r[k])<tol,(r,a,k)
    for k in ('critical','brew'):
        assert (a[k] is None and r[k] is None) or abs(a[k]-r[k])<1e-9
    if not near:
        assert r['state']==a['state'];assert (r['tt'] is None and a['tt'] is None) or abs(r['tt']-a['tt'])<1e-6
    for k in ('S','P'):
        assert math.isclose(r['err'+k],abs(r['R'+k.lower()]-r['R0']),abs_tol=1e-14)
    assert r['balance']<=1e-14
    return max(abs(a[k]-r[k]) for k in ('Rs','Rp','Ts','Tp')),near
if __name__=='__main__':
    raw=json.loads((p/'evidence/experiment.json').read_text())['data'];assert len(raw)==98
    values=[check(x) for x in raw];csvdata={r['metric']:float(r['value']) for r in csv.DictReader((p/'evidence/summary.csv').open())}
    assert csvdata==dict(count=98,errS=max(r['errS'] for r in raw),errP=max(r['errP'] for r in raw),energyError=max(r['balance'] for r in raw))
    extra=[]
    for n,m in ((1,3),(3,1),(1.0000000001,1),(1,1.0000000001),(1.5,1.5),(2.97,1.01)):
        ang=oracle(n,m,0)
        t=[0,1e-9,45,89.9]
        if ang['brew'] is not None:t.append(ang['brew'])
        c=ang['critical']
        if c is not None and c<89.8999:t.extend([c-.000001,c,c+.000001])
        extra.extend((n,m,x) for x in t)
    actual=candidate(p,'const M=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>M.solve(...x))))')
    values.extend(check(r) for r in actual)
    print('PASS',sha(p),'98 archived and',len(extra),'boundary cases, independent 60-digit admittance power flux; max off-exactcritical',max(v for v,b in values if not b),'near-exact',max(v for v,b in values if b),'CSV max exact')
