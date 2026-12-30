from native import *
from statistics import median
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[-1000000000,1000000000,999999999,-1000000000],[2,2,2],[9,1,7,3,5],[0]]:
   p.fill('#a',','.join(map(str,a)));assert p.locator('#k').is_disabled()
   p.click('#go');assert f'中位数 {median(a):g}' in p.locator('#result').inner_text() or f'中位数 {median(a)}' in p.locator('#result').inner_text()
   assert p.locator('#table tbody tr').count()==len(a)
   if len(a)>1:
    p.click('#prev');assert p.locator('#step').inner_text()==f'{len(a)-1} / {len(a)}'
    s=median(a[:-1]);assert p.locator('#result').inner_text().split(' ·')[0]=='中位数 '+(str(int(s))if s==int(s)else str(s))
    p.click('#next');assert p.locator('#next').is_disabled()
  p.fill('#a','1000000001');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh streams, actual prefix step / extreme values / duplicate and stale/invalid')
