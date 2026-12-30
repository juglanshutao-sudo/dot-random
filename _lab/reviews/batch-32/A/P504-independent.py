import sys,json,math,cmath,random
from pathlib import Path
from scipy.integrate import quad
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def principal(z):
    a=cmath.phase(z);return math.pi if a==-math.pi else a
def oracle(cx,cy,r,k,start,t):
    center=complex(cx,cy);th=math.radians(start);omega=2*math.pi*k
    z=lambda u:center+r*cmath.exp(1j*(th+omega*u))
    z0=z(0);v=z(t)
    # Integrate derivative of argument along actual path, splitting near closest approach.
    def f(u):
        a=r*cmath.exp(1j*(th+omega*u))
        return (1j*omega*a/(a+center)).imag
    # nearest point angles opposite center, include all critical times plus small symmetric offsets to resolve spikes.
    breaks=[]
    if t>0 and center:
        theta=cmath.phase(center)+math.pi
        for i in range(-8,9):
            u=(theta+2*math.pi*i-th)/omega
            if 0<u<t:breaks.append(u)
    integral=quad(f,0,t,points=sorted(set(breaks)),epsabs=1e-10,epsrel=1e-10,limit=400)[0] if t else 0
    p=principal(v);cont=principal(z0)+integral
    return dict(x=v.real,y=v.imag,principal=p,real=math.log(abs(v)),cont=cont,branch=round((cont-p)/(2*math.pi)))
if __name__=='__main__':
    cases=[(0,0,1,2,0),(-1.4,0,.8,1,10),(.5,.3,1,-2,45),(0,0,1,-3,-180),(0,0,1,3,180),(.9999,0,1,1,0),(1.0001,0,1,-1,20),(-2,2,.1,3,180),(0,-.2,.3,3,0)]
    times=[0,.013,.125,.25,.37,.5,.667,.9,1]
    data=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>{let z=M.make(...x);return {winding:z.winding,minDist:z.minDist,at:'+json.dumps(times)+'.map(t=>z.at(t))}})))')
    maxerr=0
    for args,row in zip(cases,data):
        cx,cy,r,k,start=args;d=math.hypot(cx,cy)
        assert row['winding']==(k if d<r else 0) and abs(row['minDist']-abs(d-r))<1e-12
        for t,q in zip(times,row['at']):
            a=oracle(*args,t)
            for name in ('x','y','real','cont'):
                assert abs(q[name]-a[name])<2e-8,(args,t,name,q,a)
                maxerr=max(maxerr,abs(q[name]-a[name]))
            # At exact negative-real branch endpoints, enforce modulo equality and candidate canonical convention.
            assert abs(cmath.exp(1j*q['principal'])-cmath.exp(1j*a['principal']))<1e-10
            if abs(abs(a['principal'])-math.pi)>1e-12:assert q['branch']==a['branch']
            assert abs(q['cont']-q['principal']-2*math.pi*q['branch'])<1e-10
        assert abs(row['at'][-1]['cont']-row['at'][0]['cont']-2*math.pi*row['winding'])<1e-10
    invalid=[(1,0,1,1,0),(1.000001,0,1,1,0),(0,0,0,1,0),(0,0,1,0,0),(0,0,1,4,0),(0,0,1,1,181)]
    assert candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(invalid)+'.map(a=>{try{M.make(...a);return false}catch{return true}})))')==[True]*len(invalid)
    print('PASS',sha(p),'9 curves 81 independent complex path-coordinate and adaptive argument-integral samples incl ± winding, near-origin both sides, exact branch cut; six invalids; maximum coordinate/log/continuous error',maxerr)
