from pathlib import Path
import json,gzip,mpmath as mp,numpy as np
mp.mp.dps=60
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
delta=0
for d in R:
 q=mp.mpf(str(d['q']));ratio=mp.mpf(str(d['ratio']));N=d['N'];a=mp.sinc(mp.pi*q)
 assert abs(d['amp']-a)<1e-13 and abs(d['exact']-a*a)<1e-13
 assert abs(d['angle']-mp.degrees(mp.asin(q/ratio)))<1e-11
 for k,shift in [('mid',.5),('trap',0.)]:
  pts=np.arange(N+(k=='trap'),dtype=float);weights=np.ones_like(pts)/N
  if k=='trap':weights[[0,-1]]*=.5
  v=weights@np.exp(2j*np.pi*float(q)*((pts+shift)/N-.5))
  z=d[k];ref=complex(z['re'],z['im']);delta=max(delta,abs(v-ref));assert abs(v-ref)<1e-12 and abs(z['I']-abs(v)**2)<1e-12 and abs(z['err']-abs(v-complex(a)))<1e-12
print('PASS',len(R),'independent mpmath sinc and complex vector sums, phase sampling aliases and zero minima, max amplitude delta',delta)
