from pathlib import Path
import json,math,numpy as np
from scipy.special import jn_zeros,jv
from scipy.optimize import brentq
D=json.loads(Path('evidence/experiment.json').read_text());R=D['data'];assert len(R)==36
roots={m:jn_zeros(m,6)for m in range(6)};delta=0
for r in R:
 m,n=r['m'],r['n'];x=roots[m][n-1];assert abs(r['root']-x)<1e-11
 delta=max(delta,abs(r['root']-x));a,b=r['bracket'];assert a<=x<=b
 beta=(n+m/2-.25)*math.pi;corr=beta-(4*m*m-1)/(8*beta)
 assert abs(r['beta']-beta)<1e-13 and abs(r['corr']-corr)<1e-13
 assert abs(r['errBeta']-abs(beta/x-1))<1e-12 and abs(r['errCorr']-abs(corr/x-1))<1e-12
 assert abs(jv(m,r['root']))<1e-12
 assert np.allclose(r['nodes'],roots[m][:n-1]/x,rtol=1e-12,atol=1e-13)
 for v in r['conv']:
  N=v['N'];theta=2*np.pi*np.arange(N)/N
  def fn(t):return float(np.real(np.exp(1j*(m*theta-t*np.sin(theta))).mean()))
  if fn(a)*fn(b)>0:assert v['x'] is None and v['err']is None,(r,v)
  else:
   y=brentq(fn,a,b,xtol=1e-13)
   assert abs(v['x']-y)<2e-11 and abs(v['err']-abs(y-x)/x)<2e-12
s=D['summary'];assert s['count']==36 and s['correctionBetter']==sum(r['errCorr']<r['errBeta']for r in R)and s['plainBetter']==sum(r['errBeta']<r['errCorr']for r in R)
for i,v in enumerate(s['conv']):
 rr=[r['conv'][i]['err']for r in R if r['conv'][i]['err']is not None];assert v['found']==len(rr)and v['maxErr']==max(rr)
print('PASS all 36 Bessel roots vs scipy jn_zeros, J_m residual, radial node ratios, asymptotic errors and 180 discrete-quadrature root checks with independent complex trapezoidal + brentq; max root delta',delta)
print('Summary corrected/plain',s['correctionBetter'],s['plainBetter'],s['conv'])
