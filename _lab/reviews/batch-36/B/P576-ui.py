from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('hist',str(Path(__file__).with_name('P576-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[],[3,3,0,3,3],[2,1,5,6,2,3],[1000000]*80,[0]*80]:
   p.fill('#a',','.join(map(str,a)));p.click('#go');z=R.brute(a)
   assert f'最大面积 {z["area"]}' in p.locator('#result').inner_text()
   assert p.locator('#graph rect').count()==len(a)+(z['area']>0)
   if z['area']:assert f'柱区间 [{z["l"]},{z["r"]}]' in p.locator('#result').inner_text()
  p.fill('#a','-1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'5 actual histogram cases incl empty/tie/maximum80 and zero bars, exact interval witness and chart, invalid')
