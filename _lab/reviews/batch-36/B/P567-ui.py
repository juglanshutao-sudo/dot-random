from native import *
from importlib.machinery import SourceFileLoader
from reference import min_circle
import numpy as np,re
R=SourceFileLoader('circle',str(Path(__file__).with_name('P567-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,seed,t,order in [(8,19,'duplicate',7),(16,33,'line',17),(24,52,'cluster',123)]:
   p.select_option('#n',str(n));p.select_option('#type',t);p.fill('#seed',str(seed));p.fill('#order',str(order));assert not p.locator('#metrics').inner_text()
   p.click('#run');z=p.evaluate('a=>{let p=C.points(...a.slice(0,3));return {p,r:C.compare(p,a[3])}}',[n,seed,t,order])
   opt,center=min_circle(z['p'])
   for k in ['inc','ex']:
    c=z['r'][k]['c'];R.cert(z['p'],c);assert np.allclose([c['x'],c['y'],c['r']],[*center,opt],atol=1e-7,rtol=0)
   assert f'半径 {opt:.5f}' in p.locator('#metrics').inner_text() and p.locator('#plot circle').count()==n+4
  p.fill('#seed','-1');p.click('#run');assert not p.locator('#metrics').inner_text()
  done(p,e,req,w,'3 fresh duplicate/line/cluster masks, exact circles via boundary certificate & enumeration, plotted count/stale/invalid')
