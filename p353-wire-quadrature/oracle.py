import json,mpmath as mp
from pathlib import Path
r=Path(__file__).resolve().parent;mp.mp.dps=55
raw=json.loads((r/'evidence/experiment.json').read_text());seen={};err=mp.mpf(0)
for z in raw:
 key=(z['L'],z['x'],z['r'],z['I'])
 if key not in seen:
  L,x,rho,I=map(lambda x:mp.mpf(str(x)),key);a=-L/2-x;b=L/2-x
  knots=[a,b]
  if a<0<b:knots=[a,0,b]
  ref=mp.mpf('1e-7')*I*mp.quad(lambda s:rho/(s*s+rho*rho)**mp.mpf('1.5'),knots)
  seen[key]=ref
 err=max(err,abs(mp.mpf(str(z['exact']))/seen[key]-1))
print('55-digit independent numerical quadrature geometry count',len(seen),'maximum relative difference in closed form',err)
assert err<mp.mpf('1e-12')
