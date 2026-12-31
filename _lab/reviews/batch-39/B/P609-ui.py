from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('loop',str(Path(__file__).with_name('P609-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for rho,z,N in [(0,-1,16),(.85,.1,64),(2.5,-.5,1024)]:
   p.fill('#rho',str(rho));p.fill('#z',str(z));p.select_option('#N',str(N));assert p.locator('#metrics b').count()==0
   p.click('#solve');v=R.discrete(rho,z,N);q=list(map(float,p.locator('#metrics b').all_inner_texts()))
   assert np.allclose(q[:3],[*v[:2],np.linalg.norm(v[:2])],rtol=6e-6,atol=1e-10)
   assert p.locator('#rows tr').count()==4 and p.locator('#chart line').count()==1
  p.fill('#rho','1');p.fill('#z','0');p.click('#solve');assert p.locator('#metrics b').count()==0
  done(p,e,req,w,'3 fresh dimensionaless field samples incl symmetry/near-boundary/negative z and singular exclusion')
