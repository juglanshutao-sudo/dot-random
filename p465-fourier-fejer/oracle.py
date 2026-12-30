
from pathlib import Path
import json,numpy as np
data=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())['data']
x=(np.arange(2048)+.5)/2048-.5
error=0
for r in data:
 d,n=r['d'],r['n'];k=np.r_[np.arange(-n,0),np.arange(1,n+1)]
 # Complex antiderivative over [-d/2,d/2], independent two-sided expansion.
 c=(np.exp(-1j*np.pi*k*d)-np.exp(1j*np.pi*k*d))/(-2j*np.pi*k)
 waves=np.exp(2j*np.pi*x[:,None]*k[None,:])
 s=d+(waves@c).real
 f=d+(waves@(c*(1-np.abs(k)/(n+1)))).real
 exact=np.where(np.abs(np.abs(x)-d/2)<1e-12,.5,np.where(np.abs(x)<d/2,1,0))
 near=np.abs(np.abs(x)-d/2)<=.05
 assert int(near.sum())==r['nearCount']
 for i,v in enumerate([s,f]):
  z=r['rows'][i]; metrics={'min':float(v.min()),'max':float(v.max()),'near':float(np.abs(v-exact)[near].mean()),'far':float(np.abs(v-exact)[~near].mean()),'overshoot':max(0,float(v.max())-1,-float(v.min()))}
  dif=max(abs(z[k]-w) for k,w in metrics.items());assert dif<1e-11,(r['d'],r['n'],i,dif)
  error=max(error,dif)
  for j,probe in enumerate(r['probes']):
   e=abs(v[j*257]-probe[['s','f'][i]]);assert e<1e-11;error=max(error,e)
print('PASS',len(data),'independent complex analytic coefficient grid references,',len(data)*2048,'sample pairs; max difference',error)
