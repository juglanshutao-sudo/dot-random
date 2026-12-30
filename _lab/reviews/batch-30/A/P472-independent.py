import sys,json,math,itertools,cmath
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def oracle(fx,fy,phase,B,u):
    g=math.gcd(fx,fy);a,b=fx//g,fy//g
    # normalized phase with complex exponentials, no sampled period search.
    x=cmath.exp(2j*math.pi*a*u).imag
    y=B*(cmath.exp(2j*math.pi*b*u)*cmath.exp(1j*math.radians(phase))).imag
    return x,y,1/g,a,b
if __name__=='__main__':
    cases=[(a,b,(-180,-90,0,45,90,180)[(a+b)%6],(.2,1,2)[(a+2*b)%3]) for a,b in itertools.product(range(1,13),repeat=2)]
    u=[0,.001,.125,.333,.5,.999,1,1.25]
    data=candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(a=>{let z=m.make(...a);return {T:z.T,a:z.a,b:z.b,g:z.g,closure:z.closure,at:'+json.dumps(u)+'.map(x=>z.at(x*z.T))}})))')
    for arg,r in zip(cases,data):
        a,b,ph,B=arg;assert r['T']==1/math.gcd(a,b) and r['g']==math.gcd(a,b) and r['a']==a//r['g'] and r['b']==b//r['g']
        assert r['closure']<1e-12 and math.gcd(r['a'],r['b'])==1
        for t,z in zip(u,r['at']):
            x,y,*_=oracle(*arg,t);assert abs(z['x']-x)<1e-13 and abs(z['y']-y)<1e-13
        for k in ('x','y'):assert abs(r['at'][0][k]-r['at'][6][k])<1e-12
    invalid=[(0,1,0,1),(13,1,0,1),(1.5,1,0,1),(1,1,181,1),(1,1,0,.19),(1,1,0,2.01)]
    res=candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(invalid)+'.map(a=>{try{m.make(...a);return false}catch{return true}})))')
    assert res==[True]*len(invalid)
    print('PASS',sha(p),'all144 frequency pairs, 1152 independent complex-exponential points (incl periodic extension), coprime ratios and exact common periods/closure; six invalid domain checks')
