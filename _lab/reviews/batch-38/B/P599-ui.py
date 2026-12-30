from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('catmull',str(Path(__file__).with_name('P599-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i,n in [(0,8),(1,32),(5,64)]:
   p.select_option('#set',str(i));p.select_option('#n',str(n));assert not p.locator('#metrics').inner_text();p.click('#run')
   z=p.evaluate('a=>{let d=C.datasets[a[0]];return [0,.5].map(x=>({p:d.p,...C.metric(d.p,x,a[1])}))}',[i,n])
   for q in z:R.check(q)
   assert p.locator('#plot path').count()>=5 and p.locator('#metrics div').count()==2
  done(p,e,req,w,'3 fresh curve input/spacing settings, independent Hermite points & metric checks, native SVG and stale')
