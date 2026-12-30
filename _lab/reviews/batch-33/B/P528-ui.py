from native import *
from reference import stabbing_brute
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[],[[-1000,0],[0,1000]],[[1,1],[2,3],[3,4],[5,5]],[[i,i] for i in range(16)]]:
   p.fill('#intervals','\n'.join(','.join(map(str,x)) for x in a));assert p.locator('#graph svg').count()==0
   p.click('#go');n,_=stabbing_brute(a);assert f'最少 {n} 个点' in p.locator('#result').inner_text();assert p.locator('#table tbody tr').count()==len(a)
  p.fill('#intervals','5,1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual interval sets incl empty/shared boundary/16 points, stale and invalid')
