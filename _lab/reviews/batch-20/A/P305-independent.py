import sys,json,math,subprocess,csv
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.optimize import brentq
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text())
@lru_cache(None)
def roots(bi):
 # continuous nonsingular characteristic f=lambda*sin(lambda)-Bi*cos(lambda); no tangent poles
 return np.array([brentq(lambda x:x*math.sin(x)-bi*math.cos(x),k*math.pi,(k+.5)*math.pi,xtol=1e-14) for k in range(128)])
def check(r):
 bi,fo,n=[r[k] for k in ['Bi','Fo','N']];l=roots(bi)
 c=2*np.sin(l)/(l+np.sin(l)*np.cos(l)); amp=c*np.exp(-l*l*fo);a=np.array([amp,amp*np.sinc(l/np.pi),amp*np.cos(l)])
 for i,k in enumerate(['center','mean','surface']):
  assert abs(a[i,:n].sum()-r[k])<1e-13 and abs(a[i].sum()-r['reference'][k])<1e-13
 for i,t in enumerate(r['terms']):
  assert t['k']==i and abs(t['lambda']-l[i])<1e-12 and abs(t['C']-c[i])<1e-13 and abs(t['amp']-amp[i])<1e-13
 actual=float(max(abs(a[:,:n].sum(axis=1)-a.sum(axis=1))))
 # absolute series upper bound numerically evaluated actual omitted coefficients; roundoff slack.
 tail=np.sum(abs(amp[n:]));assert tail<=r['tail']+1e-14 and abs(actual-r['maxDiff'])<1e-13
 assert r['converged']==(r['tail']<=1e-10)
 assert abs(r['lumped']-math.exp(-bi*fo))<1e-14
 assert abs(r['centerError']-(r['lumped']-r['reference']['center']))<1e-14
 assert abs(r['meanError']-(r['lumped']-r['reference']['mean']))<1e-14
 assert math.isclose(r['tail'],4/(2*math.pi*n-1)*math.exp(-(math.pi*n)**2*fo)/(-math.expm1(-math.pi**2*fo*(2*n+1))),rel_tol=2e-13,abs_tol=1e-300)
assert len(rows)==140
for r in rows:check(r)
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),rows):
 for k,v in a.items():
  z=r['reference']['center'] if k=='refCenter' else r['reference']['mean'] if k=='refMean' else r[k]
  assert v==str(z).lower() if isinstance(z,bool) else float(v)==z
extra=[(b,f,n) for b in [.01,.15,2.1,5] for f in [.05,1.3,10] for n in [1,2,64]]
data=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(JSON.parse(process.argv[1]).map(x=>M.solve(...x))))",json.dumps(extra)],cwd=p))
for r in data:check(r)
print(len(rows),'archive+',len(data),'edges; brentq independent roots, coefficient/amp mean/surface/center, tail & CSV all PASS; converged',sum(r['converged'] for r in rows))
