from native import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('rings',str(Path(__file__).with_name('P561-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for rad,lam,n,m,t in [(1,700,1,50,'bright'),(1000,400,1.5,1,'dark'),(5,532,1.27,17,'bright')]:
   for id,v in [('R',rad),('lam',lam),('n',n),('m',m)]:p.fill('#'+id,str(v))
   p.select_option('#type',t);assert p.locator('#metrics b').count()==0
   p.click('#solve');_,x,y,rel,ang=R.calc(rad,lam,n,m,t)
   assert np.allclose(list(map(float,p.locator('#metrics b').all_inner_texts())),[x,y,100*rel,ang],rtol=6e-6,atol=1e-10)
   assert p.locator('#chart circle').count()==2*(m+1)
  p.fill('#R','0');p.click('#solve');assert p.locator('#metrics b').count()==0
  done(p,e,req,w,'3 fresh n/order/radius edge cases, precise sagitta and plotted circles, stale/invalid')
