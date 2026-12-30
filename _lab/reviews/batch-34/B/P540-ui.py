from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('gridcheck',str(Path(__file__).with_name('P540-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,g in [(2,16),(4,0),(3,8)]:
   p.select_option('#n',str(n));p.select_option('#g',str(g))
   for id,flat in [('normal',False),('flat',True)]:
    a=p.evaluate('''id=>{let box=document.getElementById(id),r=box.getBoundingClientRect(),items=[...box.querySelectorAll('.tile')].map(t=>{let v=t.getBoundingClientRect();return[v.left-r.left,v.top-r.top,v.width,v.height]});return{width:r.width,items,wrapper:box.querySelector('.wrap').getClientRects().length,domCount:box.childElementCount}}''',id)
    R.audit({'n':n,'gap':g,'flat':flat,'actual':a})
   assert p.locator('#rows tr').count()==10
   assert '1 → 0' in p.locator('#status').inner_text() and '3 → 3' in p.locator('#status').inner_text()
  done(p,e,req,w,'3 fresh column/gap configurations / 6 actual native grid geometry checks and live table')
