from common import *
import cmath,math
p=Path(sys.argv[1]).resolve(); assert sha(p)=='52edc01cceb6b855f5510f2a02c4961272547e68d254b37c11a90eaa31897c50'
pi=math.pi;modes=[(-1,1,0,pi/2),(-1,.8,-pi/2,pi/2),(-1,1,0,2*pi),(-1,1,0,4*pi)]
def ref(x,y,a,b,c,d):
    z=cmath.exp(complex(x,y));arg=cmath.phase(z)
    if abs(arg+pi)<1e-12:arg=pi
    twins=[y+n*2*pi for n in range(-4,5) if c-1e-11<=y+n*2*pi<=d+1e-11]
    return [z.real,z.imag],twins,arg,abs(z),abs(z)**2
def tests():
    rng=random.Random(664);cases=[]
    for a,b,c,d in modes:
        cases += [(x,y,a,b,c,d)for x in [a,0,b]for y in [c,(c+d)/2,d]]
        cases += [(rng.uniform(a,b),rng.uniform(c,d),a,b,c,d)for _ in range(64)]
    actual=candidate(p,'const {probe}=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>probe(...c))))')
    import numpy as np
    maxerr=0
    for c,r in zip(cases,actual):
        e=ref(*c)
        for k,v in zip(('z','twins','arg','scale','jac'),e):
            assert np.shape(r[k])==np.shape(v)
            j=np.max(np.abs(np.array(r[k])-v));assert j<1e-12;maxerr=max(maxerr,j)
    print('PASS',len(cases),'complex exp probes, closed-window twins, phase and local Jacobian; max',maxerr)
if __name__=='__main__':tests()
