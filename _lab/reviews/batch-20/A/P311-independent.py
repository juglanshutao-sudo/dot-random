import json,sys,csv,math
from pathlib import Path
import numpy as np
from fractions import Fraction
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/raw.json').read_text())
def true(kind,f,phase,n):
 if kind=='constant':return np.full((n,n),.37)
 def stripe(t,phase):
  p=Fraction(str(phase));u=Fraction(t,n)*f+p
  # antiderivative of alternating square wave as triangular wave in [0,1], period 2.
  r=u%2;return min(r,2-r)
 def axis(phase):
  if kind=='sine':
   return np.sin(2*np.pi*(f*(np.arange(n)+.5)/n+phase))*np.sinc(f/n)
  return np.array([float((stripe(i+1,phase)-stripe(i,phase))*n/f) for i in range(n)])
 return (.5+.5*np.outer(axis(float(Fraction(str(phase))+Fraction(13,100))),axis(phase)))
total=0;mx=0
for r in rows:
 S,D=r['src'],r['dst'];source=true(r['kind'],r['f'],r['p'],S);truth=true(r['kind'],r['f'],r['p'],D)
 # area overlap in common integer denominator D*S, two independent 1D matrix products.
 W=np.array([[max(0,min((i+1)*S,(j+1)*D)-max(i*S,j*D))/S for j in range(S)] for i in range(D)])
 ix=np.array([min(S-1,(2*i+1)*S//(2*D)) for i in range(D)])
 A=W@source@W.T;N=source[np.ix_(ix,ix)]
 for k,a in [('source',source),('truth',truth),('area',A),('nearest',N)]:
  d=np.max(abs(a.flatten()-r[k]));mx=max(mx,d);assert d<1e-12
  total+=a.size
 assert abs(np.mean((A-truth)**2)-r['areaMSE'])<1e-13
 assert abs(np.mean((N-truth)**2)-r['nearestMSE'])<1e-13
 if D==8:assert r['areaMSE']<1e-25
for a,r in zip(csv.DictReader((p/'evidence/experiment.csv').open()),rows):
 for k,v in a.items():
  z=r['p'] if k=='phase' else r[k]
  assert v==z if isinstance(z,str) else abs(float(v)-z)<=5.001e-13
assert len(rows)==24
print(len(rows),'cases',total,'pixel values, exact integer overlap and triangular primitive/sinc, max absolute diff',mx,'area wins',sum(r['areaMSE']<r['nearestMSE']-1e-12 for r in rows),'losses',sum(r['areaMSE']>r['nearestMSE']+1e-12 for r in rows))
