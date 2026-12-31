from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P633-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for i,pad,border in [(0,30,8),(1,12,4),(3,0,8),(2,30,0)]:
   p.select_option('#size',str(i));p.select_option('#p',str(pad));p.select_option('#b',str(border))
   for r in p.evaluate('records'):R.check(r)
   for id in ['content','border']:
    a=p.locator('#'+id).evaluate("e=>{let r=e.getBoundingClientRect(),cs=getComputedStyle(e);return [r.width,r.height,cs.boxSizing,cs.paddingTop,cs.borderTopWidth]}")
    assert a[2:]==[id+'-box',f'{pad}px',f'{border}px']
  done(p,e,req,w,'4 actual configurations incl overconstrained/per cent, computed box mode and padding/border')
