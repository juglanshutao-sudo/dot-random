from pathlib import Path
import json,gzip,numpy as np
from scipy.special import ellipk
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==105
delta=0
for d in R:
 r=d['r'];theta=np.deg2rad(d['deg']);n=d['N'];a=r*r+1;b=2*r*np.sin(theta)
 ref=2/np.pi*ellipk(2*b/(a+b))/np.sqrt(a+b)
 numeric=np.mean(1/np.sqrt(a-b*np.cos(2*np.pi*(np.arange(n)+.5)/n)))
 mono=1/r;quad=mono-(3*np.cos(theta)**2-1)/(4*r**3)
 for k,v in [('numeric',numeric),('ref',ref),('refHalf',ref),('mono',mono),('quad',quad)]:
  err=abs(d[k]-v)/ref;delta=max(delta,err);assert err<1e-12
 for k,v in [('numericErr',abs(numeric-ref)/ref),('monoErr',abs(mono-ref)/ref),('quadErr',abs(quad-ref)/ref)]:assert abs(d[k]-v)<1e-12
print('PASS 105 independent elliptic complete-integral reference and vectorized ring quadrature / multipole error, max rel delta',delta)
