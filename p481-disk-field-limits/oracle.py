
from pathlib import Path
import json,mpmath as mp
mp.mp.dps=60
data=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text())['data'];mx=mp.mpf(0);me=mp.mpf(0)
for row in data:
 q=mp.mpf(str(row['z']))/mp.mpf(str(row['r']))
 # Independent dimensionless Coulomb ring integration; partition at q decades near tiny q.
 cuts=[mp.mpf('0')]+[q*mp.mpf(10)**k for k in range(-2,8) if 0<q*mp.mpf(10)**k<1]+[mp.mpf('1')]
 E=mp.quad(lambda t:q*t/(t*t+q*q)**mp.mpf('1.5'),cuts)
 err=abs(mp.mpf(row['exact'])/E-1);assert err<mp.mpf('1e-13'),(q,err);mx=max(mx,err)
 for k,ref in [('ep',1/E-1),('ec',mp.mpf('.5')/q**2/E-1)]:
  dif=abs(mp.mpf(row[k])-ref)/abs(ref);assert dif<mp.mpf('1e-6'),(q,k,dif);me=max(me,dif)
print('PASS',len(data),'independent high-precision ring integration cases; max exact relative difference',mp.nstr(mx,10),'max approximation-error relative difference',mp.nstr(me,10))
