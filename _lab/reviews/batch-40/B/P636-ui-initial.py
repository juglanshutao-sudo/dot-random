from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P636-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w);cdp=p.context.new_cdp_session(p);cdp.send('Accessibility.enable');doc=cdp.send('DOM.getDocument')['root']['nodeId'];node=cdp.send('DOM.querySelector',{'nodeId':doc,'selector':'#meter'})['nodeId']
  for I,J,K,L in [(0,0,0,5),(4,2,3,1),(2,3,1,4),(1,2,0,3),(3,1,2,2)]:
   for id,v in [('range',I),('band',J),('optimum',K),('value',L)]:p.select_option('#'+id,value=str(v))
   p.wait_for_function('v=>[record.i,record.j,record.k,record.l].join()===v.join()',arg=[I,J,K,L],timeout=5000);r=p.evaluate('record');R.check(r);q=cdp.send('Accessibility.getPartialAXTree',{'nodeId':node,'fetchRelatives':False})['nodes'][0]
   assert q['role']['value']=='meter'and q['name']['value']=='实验量表'
   n=r['native'];props={x['name']:x['value']['value'] for x in q['properties'] if x['name'] in ['valuemin','valuemax']}
   assert q['value']['value']==n['value'] and props=={'valuemin':n['min'],'valuemax':n['max']}
   assert p.locator('#rows tr').count()==6
  done(p,e,req,w,'5 actual native configurations incl missing/invalid min max and crossed thresholds; actual AX role/name')
