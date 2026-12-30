import sys,json,math,random
from pathlib import Path
from scipy.integrate import quad
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def oracle(turns,r0,ratio,typ,t):
    T=turns*2*math.pi
    gain=(ratio-1)/T;loggain=math.log(ratio)/T
    if typ=='a':r=r0*(1+gain*t);dr=r0*gain
    else:r=r0*ratio**(t/T);dr=loggain*r
    x=r*math.cos(t);y=r*math.sin(t)
    dx=dr*math.cos(t)-y;dy=dr*math.sin(t)+x
    angle=math.degrees(math.acos(dr/math.hypot(r,dr)))
    return dict(r=r,dr=dr,x=x,y=y,dx=dx,dy=dy,angle=angle)
def length(turns,r0,ratio,typ):
    return quad(lambda t:math.hypot(*(oracle(turns,r0,ratio,typ,t)[k] for k in ('dx','dy'))),0,turns*2*math.pi,epsabs=1e-9,epsrel=1e-12)[0]
if __name__=='__main__':
    rng=random.Random(456)
    cases=[(turns,r,ratio) for turns in (1,6) for r in (1,100) for ratio in (1.1,20)]+[(rng.randint(1,6),rng.uniform(1,100),rng.uniform(1.1,20)) for i in range(24)]
    vals=[0,.001,.15,.37,.5,.999,1]
    actual=candidate(p,'const M=require("./core.js"); console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>{let z=M.make(...x);return {T:z.T,r0:z.r0,r1:z.r1,increment:z.increment,factor:z.factor,at:["a","l"].map(k=>'+json.dumps(vals)+'.map(v=>z.at(k,v*z.T))),length:["a","l"].map(k=>z.length(k))}})))')
    maxerr=0
    for a,r in zip(cases,actual):
        n,r0,ratio=a
        assert math.isclose(r['r1'],r0*ratio)
        assert math.isclose(r['increment'],r0*(ratio-1)/n,rel_tol=1e-12) and math.isclose(r['factor'],ratio**(1/n),rel_tol=1e-12)
        for i,typ in enumerate(('a','l')):
            L=length(*a,typ);maxerr=max(maxerr,abs(r['length'][i]/L-1))
            assert math.isclose(r['length'][i],L,rel_tol=1e-11)
            for f,v in zip(vals,r['at'][i]):
                want=oracle(*a,typ,f*n*2*math.pi)
                assert all(math.isclose(v[k],z,abs_tol=1e-10,rel_tol=1e-11) for k,z in want.items())
    print('PASS',sha(p),'32 configurations, 448 point/derivative/tangent checks, 64 independent adaptive quadrature lengths, max relative discrepancy',maxerr)
