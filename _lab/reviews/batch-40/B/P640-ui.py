from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P640-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[-1],[-1,3,0,2],[-1]+list(range(13))]:
   p.fill('#a',','.join(map(str,a)));assert p.locator('#graph').inner_html()=='';p.click('#go')
   cost,k,dp=R.ref(a);assert p.locator('#result').inner_text()==f'最少支配点 {cost} · 独立穷举 {cost} · 合法子集 {k}'
   tab=[r.locator('td').all_inner_texts()for r in p.locator('#table tbody tr').all()];assert [x[2:5]for x in tab]==[['∞'if v is None else str(v)for v in row]for row in dp];assert all(x[6]for x in tab)
  p.fill('#a','-1,2,1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual singleton/nonordered/chain14, every state and coverage witness, stale/invalid')
