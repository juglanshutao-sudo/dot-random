import json,math,numpy as np
from fractions import Fraction as F
rows=json.load(open('evidence/experiment.json'));assert len(rows)==216
maxerr=0
for r in rows:
 s=r['seed'];n=r['n'];t=r['type'];xs=[]
 for i in range(n):
  s=(1664525*s+1013904223)%2**32;u=s/2**32
  x=u if t=='uniform' else (math.sqrt(u/2) if u<.5 else 1-math.sqrt((1-u)/2)) if t=='triangle' else u/2 if u<.5 else .75+(u-.5)/2
  xs.append(x)
 assert np.allclose(xs,r['xs'],atol=1e-15,rtol=0)
 iqr=float(np.quantile(xs,.75)-np.quantile(xs,.25));assert abs(iqr-r['iqr'])<1e-14
 st=min(128,math.ceil(1+math.log2(n)));fd=min(128,max(1,math.ceil(n**(1/3)/(2*iqr)))) if iqr else st
 spans={'uniform':[(0,1,0,1)],'triangle':[(0,F(1,2),4,0),(F(1,2),1,-4,4)],'mixture':[(0,F(1,4),0,2),(F(1,4),F(3,4),0,0),(F(3,4),1,0,2)]}[t]
 for key,k in [('st',st),('fd',fd)]:
  z=r[key];assert z['k']==k
  cnt=[0]*k
  for x in xs:cnt[min(k-1,math.floor(x*k))]+=1
  assert z['counts']==cnt
  d=[F(c*k,n) for c in cnt];assert all(abs(float(x)-y)<1e-14 for x,y in zip(d,z['dens']))
  # independent exact antiderivative integral (d-mx-b)^2
  ise=F(0)
  for i,y in enumerate(d):
   for l,rr,m,b in spans:
    lo=max(F(l),F(i,k));hi=min(F(rr),F(i+1,k))
    if hi<=lo:continue
    c=y-b
    ise+=c*c*(hi-lo)-c*m*(hi**2-lo**2)+F(m*m,3)*(hi**3-lo**3)
  e=abs(float(ise)-z['ise']);maxerr=max(maxerr,e);assert e<1e-13
print('PASS all216 paired cases 432 histograms, input PRNG/quantile/bin/density, exact analytic polynomial integral max delta',maxerr)
