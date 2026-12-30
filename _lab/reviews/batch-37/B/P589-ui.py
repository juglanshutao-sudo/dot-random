from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('cover',str(Path(__file__).with_name('P589-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,a in [(6,[(4,[0,1,3,4]),(4,[0,1,2]),(4,[3,4,5])]),(3,[(1,[0]),(2,[1])]),(1,[(1000,[0]),(1,[0])]),(10,[(i+1,[i])for i in range(10)])]:
   p.fill('#n',str(n));p.fill('#a','\n'.join(str(c)+': '+' '.join(map(str,s))for c,s in a));assert p.locator('#table tbody tr').count()==0
   p.click('#go');v=R.optimum(n,[{'cost':c,'mask':sum(1<<i for i in s)}for c,s in a]);assert '最优 '+('不可行'if v is None else str(v)) in p.locator('#result').inner_text()
   assert p.locator('#table tbody tr').count()==len(a)
  p.fill('#a','1: 0 0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual feasible/impossible/adversarial cases and exact optimum, actual table/stale/invalid')
