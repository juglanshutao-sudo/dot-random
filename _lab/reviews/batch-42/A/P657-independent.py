from common import *
import numpy as np
from scipy.special import ellipk
from math import *
p=Path(sys.argv[1]).resolve(); assert sha(p)=='85aca6cde65191781f14c029cb4a64ca2649c0212448c7aba27a0ea3eba5dbbb'
def ref(a,N):
    t=radians(a); k=sin(t/2)**2
    nodes=np.linspace(0,pi/2,N+1)
    y=1/np.sqrt(1-k*np.sin(nodes)**2)
    sim=(y[0]+y[-1]+4*sum(y[1:-1:2])+2*sum(y[2:-1:2]))/(3*N)
    return dict(exact=sim,s0=1,s2=1+t*t/16,s4=1+t*t/16+11*t**4/3072,s6=1+t*t/16+11*t**4/3072+173*t**6/737280),2/pi*ellipk(k)
def tests():
    raw=json.loads((p/'evidence/experiment.json').read_text())
    cases=[(r['a'],r['N'])for r in raw]; rng=random.Random(657)
    cases += [(a,N) for a in [0,.001,1,45,80,120,179.5]+[179.5*rng.random() for _ in range(12)] for N in [16,64,256,1024,4096]]
    actual=candidate(p,'const {calc}=require("./model");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>calc(...c))))')
    v=[];maxdiff=0
    for i,(case,r)in enumerate(zip(cases,actual)):
        e,true=ref(*case)
        maxdiff=max(maxdiff,max(abs(r[k]-e[k])for k in e)); assert all(abs(r[k]-e[k])<1e-11 for k in e),(case,r,e)
        if i<len(raw):assert r==raw[i]
        if case[1]==4096:v.append(abs(r['exact']-true));assert abs(r['exact']-true)<1e-10
        if case[0]>1: assert 1<=r['s2']<=r['s4']<=r['s6']<=true+1e-12
    print('PASS',len(raw),'archived +',len(cases)-len(raw),'new Simpson/series cases; max difference',maxdiff,'fine vs elliptic',max(v))
if __name__=='__main__':tests()
