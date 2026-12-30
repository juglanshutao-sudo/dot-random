import json,numpy as np
from reference import tmd
a=json.load(open('evidence/experiment.json'));errs=[]
for q in a['data']:
 z,m,f,d=(q[k] for k in ['z','mu','f','d'])
 r=np.arange(601)*.002+.4
 x=np.stack([tmd(1,m,1,m*f*f,2*z,2*m*d*f,w) for w in r])
 mag=abs(x[:,0]);bare=abs(1/(1-r*r+2j*z*r))
 assert np.allclose(mag,q['samples'],rtol=2e-11,atol=1e-11)
 assert np.isclose(max(mag),q['peak']) and np.isclose(r[np.argmax(mag)],q['peakR'])
 assert np.isclose(max(bare),q['base']) and np.isclose(mag[300],q['at1'])
 for p in q['probes']:
  assert np.allclose(x[p['i']],[complex(*p['x']),complex(*p['y'])],rtol=2e-11,atol=1e-11)
 errs.append(float(max(abs(mag-q['samples']))))
assert a['summary']['count']==27
print('PASS 27x601 complex 2x2 dynamic stiffness solves; max magnitude delta',max(errs))
