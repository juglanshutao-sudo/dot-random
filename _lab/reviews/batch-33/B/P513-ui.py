from native import *
from reference import tmd
import numpy as np
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for z,m,f,d,r in [(0.05,.1,1,0,1),(.12,.2,.7,.3,.4),(.02,.02,1.3,.02,1.6),(.07,.12,.9,.15,1.1)]:
   for id,val in zip(['z1','mu','f','z2','r'],[z,m,f,d,r]):p.locator('#'+id).fill(str(val))
   assert p.locator('#metrics b').count()==0
   p.locator('#solve').click()
   vals=list(map(float,p.locator('#metrics b').all_inner_texts()))
   x=tmd(1,m,1,m*f*f,2*z,2*m*d*f,r)
   assert np.allclose(vals[:2],abs(x),rtol=5e-5,atol=1e-10),(vals,x)
   assert p.locator('#rows tr').count()==4
  p.locator('#r').fill('2');p.locator('#solve').click();assert p.locator('#metrics b').count()==0
  done(p,e,req,w,'4 edge/ordinary independent complex solve comparisons + invalid/stale')
