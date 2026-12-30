import math,json,numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from functools import lru_cache
@lru_cache(None)
def curve_point(reverse,d):
 P=np.array([[20,95],[90,5],[230,5],[300,95]],float)
 if reverse:P=P[::-1]
 def deriv(t):
  return 3*((1-t)**2*(P[1]-P[0])+2*(1-t)*t*(P[2]-P[1])+t*t*(P[3]-P[2]))
 def s(t):return quad(lambda q:np.linalg.norm(deriv(q)),0,t,epsabs=1e-10)[0]
 L=s(1);t=0 if d<=0 else 1 if d>=L else brentq(lambda t:s(t)-d,0,1)
 p=(1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
 return L,p
def check(r):
 length=r['len'];d=r['d'];reverse=r['reverse'];o=r['off'];assert abs(d-(float(o[:-1])*length/100 if o.endswith('%')else float(o)))<1e-5
 if r['shape']=='line':
  L=280;p=[300-d if reverse else 20+d,70]
 else:L,p=curve_point(reverse,d)
 assert abs(L-length)<.15 and np.linalg.norm(np.asarray(p)-r['point'])<.2,(r,L,p)
 assert len(r['chars'])==4
 for c in r['chars']:
  assert all(math.isfinite(x) for x in c['start']+c['end']+[c['rotation']])
  if r['shape']=='line':
   for key,k in [('start','plainStart'),('end','plainEnd')]:
    ref=[300-d-c[k] if reverse else 20+d+c[k],70]
    assert np.allclose(ref,c[key],atol=.15,rtol=0)
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))['cases']
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native SVG; independent straight geometry & numerical cubic Bezier arc length/inverse point')
