import json,mpmath as mp
from pathlib import Path
mp.mp.dps=60
raw=json.loads((Path(__file__).resolve().parent/'evidence/experiment.json').read_text());err=mp.mpf(0);errdir=mp.mpf(0);counts={}
for z in raw:
 R,n1,n2,u=map(lambda x:mp.mpf(str(x)),[z['R'],z['n1'],z['n2'],z['u']]);i=mp.asin(u);q=n1*u/n2
 state='TIR' if q>1 else 'critical' if q==1 else 'straight' if n1==n2 else 'transmitted'
 assert state==z['state'];counts[state]=counts.get(state,0)+1
 theta=mp.pi-2*i if state=='TIR' else mp.asin(q)-i
 if state=='TIR':theta=mp.pi-2*i
 errdir=max(errdir,abs(mp.cos(theta)-mp.mpf(str(z['dx']))),abs(mp.sin(theta)-mp.mpf(str(z['dy']))))
 if state in ['transmitted','critical']:
  f=R*(1-mp.cos(i))-R*u/mp.tan(theta)
  err=max(err,abs(mp.mpf(str(z['focus']))/f-1))
print('60 digit angular Snell independent; states',counts,'max direction abs',errdir,'focus relative',err)
assert err<mp.mpf('1e-10') and errdir<mp.mpf('1e-13')
