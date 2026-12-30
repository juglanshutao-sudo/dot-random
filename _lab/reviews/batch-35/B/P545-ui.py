from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
S=SourceFileLoader('deb',str(Path(__file__).with_name('P545-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for mode,tau,omega,N in [(1,1,.2,16),(2,.2,10,64),(2,2.2,2.5,256)]:
   p.select_option('#mode',str(mode));p.fill('#tau',str(tau));p.fill('#w',str(omega));p.select_option('#N',str(N));assert p.locator('#metrics b').count()==0
   p.click('#solve');a=list(map(float,p.locator('#metrics b').all_inner_texts()));_,_,E,z=S.solve(mode,tau,omega,N)
   assert np.allclose(a,[E.real,-E.imag,z.real,-z.imag],rtol=7e-6,atol=1e-6);assert p.locator('#rows tr').count()==3 and p.locator('#chart polyline').count()==2
  p.fill('#w','0');p.click('#solve');assert p.locator('#rows tr').count()==0
  done(p,e,req,w,'3 fresh single/double relaxation frequencies and finite numerical response exact complex references, stale/invalid')
