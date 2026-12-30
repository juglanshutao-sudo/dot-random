from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('heat',str(Path(__file__).with_name('P577-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for N,m,r,step in [(15,1,.05,3),(63,63,20,11),(31,15,1.7,24)]:
   p.select_option('#N',str(N));p.fill('#m',str(m));p.fill('#r',str(r));p.fill('#steps',str(step));assert p.locator('#metrics b').count()==0
   p.click('#solve');z,gB,gC,u,expected=R.calc(N,m,r,step);vals=p.locator('#metrics b').all_inner_texts()
   assert np.allclose(list(map(float,vals[:3])),[z,gB,gC],rtol=6e-5,atol=1e-8) and vals[3]==('是'if gC<0 else'否')
   assert p.locator('#rows tr').count()==3 and p.locator('#profile polyline').count()==3
  p.fill('#m','99');p.click('#solve');assert p.locator('#metrics b').count()==0
  done(p,e,req,w,'3 fresh extreme/ordinary eigenmodes and alternating CN sign, native plot/table, stale invalid')
