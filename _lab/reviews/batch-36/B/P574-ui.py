from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('rgs',str(Path(__file__).with_name('P574-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,v in [(0,0),(5,31),(12,R.bell(12)-1),(25,R.bell(25)//3)]:
   p.fill('#n',str(n));p.fill('#r',str(v));assert p.locator('#table tbody tr').count()==0
   p.click('#unrank');assert p.locator('#a').input_value()==','.join(map(str,R.unrank(n,v)))
   assert f'Bell({n}) = {R.bell(n)} · 排名 {v}' in p.locator('#result').inner_text()
   p.click('#rank');assert p.locator('#r').input_value()==str(v) and p.locator('#table tbody tr').count()==n
  p.fill('#n','3');p.fill('#a','0,2,1');p.click('#rank');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual rank/unrank cases n0 to BigInt25 with closed combinatorial oracle, full trace and invalid/stale')
