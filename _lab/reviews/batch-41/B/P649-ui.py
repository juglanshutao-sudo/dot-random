from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P649-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i in [6,3,0,4,5,2,1]:
   p.select_option('#preset',value=str(i));r=p.evaluate('record');assert r['i']==i;R.check(r)
  done(p,e,req,w,'all 7 actual presets alternate invalid valid; CSS.supports CSSOM rejected declaration, computed fallback and item rects')
