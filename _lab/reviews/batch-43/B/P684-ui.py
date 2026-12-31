from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P684-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i,j in [(1,8),(3,9),(0,16),(4,11),(2,13)]:
   p.select_option('#cfg',value=str(i));p.select_option('#sample',value=str(j));assert p.evaluate('last===null');p.click('#assign')
   r=p.evaluate('last');assert r['i']==i and p.evaluate('Number(document.getElementById("sample").value)')==j;R.check(r)
  p.select_option('#cfg',value='1');l=p.locator('#number')
  for keys in ['-','1e-','0.3']:
   l.fill('');l.focus();l.press_sequentially(keys);a=p.evaluate('read(e)');assert p.evaluate('last===null');assert a['badInput']==(keys!='0.3')
   if keys=='0.3':assert a['num']==.3 and a['valid']
   else:assert a['value']=='' and a['num']is None and not a['valid']
  done(p,e,req,w,'5 actual assigned samples plus 3 true typed inputs, exact Decimal validity and stale/typed badInput')
