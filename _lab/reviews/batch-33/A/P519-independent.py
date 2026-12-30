import sys,json,csv,gzip,hashlib,math
from pathlib import Path
import numpy as np
import mpmath as mp
from common import candidate,sha
p=Path(sys.argv[1]).resolve();mp.mp.dps=60
def oracle(r,x0,d):
    # Exact specified binary64 evaluation order, independent Python iteration; high-precision short orbit only.
    x=[float(x0)];y=[float(x0+d)]
    for i in range(768):
        for q in (x,y):
            u=q[-1];q.append((r*u)*(1-u))
    diff=np.abs(np.array(x)-np.array(y));v=np.abs(r*(1-2*np.array(x[256:768])));zeros=int((v==0).sum())
    lyap=None if zeros else math.fsum(math.log(a) for a in v)/512
    first=next((i for i,a in enumerate(diff) if a>=.01),None)
    period=next((k for k in range(1,33) if np.max(abs(np.array(x[-128:])-np.array(x[-128-k:-k])))<=1e-8),None)
    # Decimal arbitrary precision independent early-step mathematical model. Do not compare chaotic long-time high-precision trajectories.
    a=mp.mpf(str(x0));R=mp.mpf(str(r))
    for i in range(1,13):
        a=R*a*(1-a);assert abs(float(a)-x[i])<1e-11
    return dict(r=r,x0=x0,d=d,x=x,y=y,lyap=lyap,zeros=zeros,first=first,period=period,tailDiff=math.fsum(diff[-128:])/128)
def check(r):
    z=oracle(r['r'],r['x0'],r['d'])
    assert r['x']==z['x'] and r['y']==z['y']
    for k in ('zeros','first','period'):assert r[k]==z[k]
    if r['lyap'] is None:assert z['lyap'] is None
    else:assert abs(r['lyap']-z['lyap'])<1e-12
    assert abs(r['tailDiff']-z['tailDiff'])<1e-13
    return z
if __name__=='__main__':
    raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
    R=json.loads(raw);assert len(R)==36
    assert [(x['r'],x['x0'],x['d']) for x in R]==[(r,s,1e-7) for r in (2.8,3.2,3.5,3.55,3.56995,3.6,3.83,3.9,4) for s in (.123,.271,.42,.5)]
    csvs=list(csv.DictReader((p/'evidence/metrics.csv').open()));assert len(csvs)==36
    for r,c in zip(R,csvs):
        check(r)
        assert float(c['r'])==r['r'] and float(c['x0'])==r['x0'] and float(c['delta'])==r['d']
        assert (None if c['finite_lyapunov']=='-Infinity' else float(c['finite_lyapunov']))==r['lyap']
        assert int(c['zero_derivatives'])==r['zeros']
        assert (int(c['first_separation_ge_0.01']) if c['first_separation_ge_0.01'] else None)==r['first']
        assert (int(c['period_candidate']) if c['period_candidate'] else None)==r['period']
        assert float(c['tail_mean_separation'])==r['tailDiff']
    extra=[(2.5,.99,1e-12),(4,.5,1e-7),(4,.123456789,1e-12),(3.999999,.001,.001),(3.57,.5,.0001),(3.83,.9,1e-7),(2.5,1e-8,.001)]
    actual=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>M.run(...x))))')
    for r in actual:check(r)
    print('PASS',sha(p),'36 archive SHA and 7 boundary cases, all',43*2*769,'binary64 trajectory values, 60-digit short orbit, independent finite Lyapunov/zeros/period/threshold/tail and CSV')
