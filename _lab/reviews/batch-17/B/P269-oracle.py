import json,gzip,hashlib,numpy as np
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read());assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment.sha256').read().split()[0]
rows=json.loads(raw);assert len(rows)==99
maxerr=0;frames=0
for r in rows:
 p=np.array(r['start']);a=p[0];ty=r['type'];t=np.arange(r['steps']+1)
 if ty=='ergodic':
  target=np.array([.6,.4]);P=np.c_[.6+(.5**t)*(a-.6),.4-(.5**t)*(a-.6)]
 elif ty=='periodic':
  target=np.array([.5,.5]);P=np.array([p if i%2==0 else p[::-1] for i in t])
 else:
  target=np.array([0,p[1]+.4*a,p[2]+.6*a]);stay=(.5**t)*a
  P=np.c_[stay,p[1]+.4*(a-stay),p[2]+.6*(a-stay)]
 avg=np.cumsum(P,axis=0)/(t[:,None]+1)
 assert np.allclose(target,r['target'],rtol=0,atol=1e-15)
 assert np.allclose(np.array(r['P']).sum(axis=1),1,rtol=0,atol=1e-15)
 assert len(r['rows'])==len(t)
 for i,z in enumerate(r['rows']):
  assert z['t']==i
  for k,x in [('p',P[i]),('avg',avg[i]),('error',np.sum(abs(P[i]-target))/2),('avgError',np.sum(abs(avg[i]-target))/2)]:
   e=np.max(abs(np.array(z[k])-x));maxerr=max(maxerr,float(e));assert e<1e-13
  frames+=1
print('PASS all99 Markov trajectories',frames,'states, analytic powers and Cesaro average max delta',maxerr)
