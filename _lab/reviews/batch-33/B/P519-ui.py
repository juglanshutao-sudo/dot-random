from native import *
import math
from reference import logistic
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for r,x,d in [(2.5,.25,1e-3),(3.2,.271,1e-7),(3.83,.42,1e-12),(4,.5,1e-7),(3.9,.123,1e-7)]:
   for id,val in [('r',r),('x',x),('d',d)]:p.locator('#'+id).fill(str(val))
   assert p.locator('#grid svg').count()==0
   p.click('#run');a=logistic(r,x,768);delta=[abs(r*(1-2*v)) for v in a[256:768]]
   L='−∞' if 0 in delta else f'{math.fsum(math.log(v) for v in delta)/512:.6f}'
   assert '有限 Lyapunov '+L in p.locator('#metrics').inner_text()
   assert p.locator('#grid svg').count()==2
  p.fill('#d','0');p.click('#run');assert p.locator('#grid svg').count()==0
  done(p,e,req,w,'5 fresh orbit runs incl superstable exact seed, stale/invalid')
