import json,mpmath as mp
from pathlib import Path
mp.mp.dps=50
raw=json.loads((Path(__file__).resolve().parent/'evidence/experiment.json').read_text())
err=mp.mpf(0);errA=mp.mpf(0)
for z in raw:
 q=mp.mpf(str(z['q']));N=z['N'];a=mp.sinc(mp.pi*q)
 errA=max(errA,abs(a-mp.mpf(str(z['amp']))))
 for method in ('mid','trap'):
  xs=[(mp.mpf(i)+mp.mpf('.5'))/N-mp.mpf('.5') for i in range(N)] if method=='mid' else [mp.mpf(i)/N-mp.mpf('.5') for i in range(N+1)]
  w=[1]*N if method=='mid' else [mp.mpf('.5')]+[1]*(N-1)+[mp.mpf('.5')]
  b=sum(v*mp.exp(2j*mp.pi*q*x) for x,v in zip(xs,w))/N
  err=max(err,abs(b-mp.mpc(str(z[method]['re']),str(z[method]['im']))))
print('50-digit independent complex sum',len(raw),'cases; max analytic amplitude difference',errA,'discrete complex difference',err)
assert err<mp.mpf('1e-12') and errA<mp.mpf('1e-13')
