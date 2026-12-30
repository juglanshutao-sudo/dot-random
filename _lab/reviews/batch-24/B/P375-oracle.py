from pathlib import Path
import json,numpy as np
from numpy.polynomial import Polynomial as P
R=json.loads(Path('evidence/raw.json').read_text());assert len(R)==36
maxdelta=0;worse=0
for r in R:
 p=np.array(r['p']);q=np.array(r['q']);curves=[P([p[0,i],3*(p[1,i]-p[0,i]),3*(p[2,i]-2*p[1,i]+p[0,i]),p[3,i]-3*p[2,i]+3*p[1,i]-p[0,i]]) for i in range(2)]
 sq=sum((c-z)**2 for c,z in zip(curves,q))
 def dist(t):return np.linalg.norm(np.array([c(t) for c in curves])-q)
 ts=[0.,1.]+[a.real for a in sq.deriv().roots() if abs(a.imag)<1e-7 and 0<=a.real<=1]
 ref=min(map(dist,ts));delta=abs(ref-r['truth']['d']);maxdelta=max(maxdelta,delta);assert delta<1e-8
 u,b=r['uniform'],r['bounded']
 assert abs(u['d']-min(dist(i/64) for i in range(65)))<1e-10
 for z in [u,b]:assert abs(dist(z['t'])-z['d'])<1e-10
 assert b['converged'] and 0<=b['gap']<=1e-4 and b['d']-ref>=-1e-9 and b['d']-ref<=b['gap']+1e-9
 assert b['evals']==2+b['splits'] and b['bounds']==1+2*b['splits']
 worse+=b['d']>u['d']+1e-10
print('PASS 36 independently polynomial stationary root exact candidates, 2340 uniform points, reported bound gaps; max root truth delta',maxdelta,'bounded distance worse',worse)
