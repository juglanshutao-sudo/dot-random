from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('progress',str(Path(__file__).with_name('P620-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  c=p.context.new_cdp_session(p);c.send('Accessibility.enable');doc=c.send('DOM.getDocument')['root']['nodeId'];nid=c.send('DOM.querySelector',{'nodeId':doc,'selector':'#bar'})['nodeId']
  for i,j in [(0,0),(2,4),(5,7),(1,5),(4,6)]:
   p.select_option('#max',str(i));p.select_option('#value',str(j))
   a=p.locator('#bar').evaluate('e=>({rawMax:e.getAttribute("max"),rawValue:e.getAttribute("value"),max:e.max,value:e.value,position:e.position,indeterminate:e.matches(":indeterminate"),labelCount:e.labels.length})');R.check(a)
   z=c.send('Accessibility.getPartialAXTree',{'nodeId':nid,'fetchRelatives':False})['nodes'][0]
   assert z['role']['value']=='progressbar' and z['name']['value']=='实验进度'
   assert ('不确定' in p.locator('#status').inner_text())==a['indeterminate']
  p.click('#batch');assert p.locator('#rows tr').count()==48
  done(p,e,req,w,'5 fresh actual native progress missing/invalid/clamped attributes and AX role/name; real DOM state, full table')
