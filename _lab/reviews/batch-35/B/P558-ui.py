from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('coins',str(Path(__file__).with_name('P558-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[8,15,3,7],[0],[1,100,1],[1000000]*40]:
   p.fill('#a',','.join(map(str,a)));assert p.locator('#left').is_disabled();p.click('#auto');score=R.ref(a)(0,len(a)-1)
   assert f'最优先手得 {score}' in p.locator('#result').inner_text()
   assert p.locator('#table tbody tr').count()==len(a)
   assert list(map(int,p.locator('#score b').all_inner_texts()))==[score,sum(a)-score]
  p.fill('#a','2,9,1,7');p.click('#go');p.click('#left');assert p.locator('#table tbody tr').count()==2;p.click('#right');assert p.locator('#left').is_disabled()
  p.fill('#a','-1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 fresh optimal automated inputs and actual interactive two turns, stale/invalid')
