from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P641-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for h,T in [(.2,200),(.025,50),(.05,100)]:
   for id,v in [('h',str(h).lstrip('0')),('T',str(T))]:p.select_option('#'+id,value=v)
   assert p.locator('#metrics b').count()==0;p.click('#solve')
   rows=[r.locator('td').all_inner_texts()for r in p.locator('#rows tr').all()]
   for name,E,er,pe in rows:
    _,x,y,z=R.ref(h,T,name)
    assert all(abs(float(a)-b)<=max(1e-9,abs(b)*6e-5)for a,b in zip([E,er,pe],[x,y,z])),(h,T,name,E,er,pe,x,y,z)
   assert p.locator('#chart polyline').count()==p.locator('#phase polyline').count()==3
  p.click('#reset');assert p.locator('#rows tr').count()==3
  done(p,e,req,w,'3 parameter combos, each method exact final metrics vs closed form, stale/reset')
