import math,sys,json
import numpy as np
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
PRESETS={
 'triangle':[[.48,0,0,.48,-.64,-.34,1],[.48,0,0,.48,.64,-.34,1],[.48,0,0,.48,0,.68,1]],
 'spiral':[[.52,-.32,.32,.52,-.58,.18,3],[.50,.29,-.29,.50,.54,.26,3],[.28,0,.18,.48,0,-.72,2]],
 'lattice':[[.56,.18,0,.42,-.62,-.50,2],[.38,-.24,.22,.48,.62,-.36,2],[.30,.20,-.18,.50,.12,.72,3]]
}
def replay(maps,seed,n):
    matrices=[np.array(m[:4]).reshape(2,2) for m in maps]; shifts=[np.array(m[4:6]) for m in maps]
    rho=max(np.linalg.svd(A,compute_uv=False)[0] for A in matrices)
    bound=max(np.linalg.norm(b) for b in shifts)/(1-rho)
    weights=np.array([m[6] for m in maps]);cdf=np.cumsum(weights)
    counts=[0]*len(maps);pos=np.zeros(2);pts=[]
    for j in range(n+120):
        seed=(1664525*seed+1013904223)%2**32
        r=(seed/2**32)*cdf[-1];k=min(int(np.searchsorted(cdf,r,side='right')),len(maps)-1)
        pos=matrices[k]@pos+shifts[k]
        assert np.linalg.norm(pos)<=bound+1e-11
        if j>=120:counts[k]+=1;pts.append([*pos,k])
    return dict(points=pts,counts=counts,rho=rho,bound=bound)
if __name__=='__main__':
    cases=[(m,s,n) for m in PRESETS.values() for s,n in [(0,1000),(4294967295,10000)]]
    cases.extend([
      ([[0,0,0,0,0,0,1],[0,0,0,0,0,0,100]],0,1000),
      ([[.92,0,0,.92,-1,1,1],[.92,0,0,.92,1,-1,100]],123,100000),
      ([[.8,0,0,.3,1,0,1.5],[0,.8,0,0,0,1,2.5],[0,0,.8,0,-1,0,5],[.2,0,0,.3,0,-1,7]],456,1000)
    ])
    pack=candidate(p,'const M=require("./core.js");console.log(JSON.stringify({presets:M.presets,cases:'+json.dumps(cases)+'.map(x=>M.sample(...x))}))')
    assert pack['presets']==PRESETS
    worst=0
    for (m,s,n),r in zip(cases,pack['cases']):
        o=replay(m,s,n)
        assert r['counts']==o['counts'] and math.isclose(r['rho'],o['rho'],abs_tol=1e-12) and math.isclose(r['bound'],o['bound'],abs_tol=1e-10)
        a=np.array(r['points']);b=np.array(o['points'])
        assert a.shape==b.shape and np.all(a[:,2]==b[:,2])
        worst=max(worst,np.max(np.abs(a[:,:2]-b[:,:2])))
        assert np.max(np.abs(a[:,:2]-b[:,:2]))<1e-11
    invalid=[([[.95,0,0,.95,0,0,1],[0,0,0,0,0,0,1]],1,1000),(PRESETS['triangle'],1,999),(PRESETS['lattice'],-1,1000),([[0,0,0,0,0,0,0],[0,0,0,0,0,0,1]],0,1000)]
    assert candidate(p,'const M=require("./core.js"); console.log(JSON.stringify('+json.dumps(invalid)+'.map(x=>{try{M.sample(...x);return false}catch{return true}})))')==[True]*4
    print('PASS',sha(p),len(cases),'independent NumPy SVD and recurrence cases,',sum(c[2] for c in cases),'points exact map indices, max coordinate discrepancy',worst,'4 model invalid rejections')
