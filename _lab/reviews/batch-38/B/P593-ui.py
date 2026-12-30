from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('quad',str(Path(__file__).with_name('P593-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for mode,a,power,N in [('sqrt',0,2,16),('sqrt',2.7,4,4096),('log',3,4,1024)]:
   p.select_option('#mode',mode);p.fill('#a',str(a));p.select_option('#p',str(power));p.select_option('#N',str(N));assert p.locator('#metrics b').count()==0
   p.click('#solve');E,D,T=R.calc(mode,a,power,N);v=list(map(float,p.locator('#metrics b').all_inner_texts()))
   assert np.allclose(v[:3],[E,D,T],rtol=8e-6,atol=1e-9) and np.isclose(v[3],abs(T-E),rtol=1e-4,atol=1e-12)
   assert p.locator('#rows tr').count()==5 and p.locator('#chart polyline').count()==2
  p.fill('#a','4');p.click('#solve');assert p.locator('#metrics b').count()==0
  done(p,e,req,w,'3 fresh singular integrals incl exact transformed constant/large N, actual chart/table, stale/invalid')
