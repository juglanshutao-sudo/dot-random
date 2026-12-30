from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('bin',str(Path(__file__).with_name('P557-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,C in [([4,4,6,6],10),([6,5,3,2,2,2],10),([5]*12,5),([8,2,7,3,5,4,1],9)]:
   p.fill('#c',str(C));p.fill('#a',','.join(map(str,a)));assert p.locator('#boxes .card').count()==0
   p.click('#go');assert f'最优 {R.optimum(a,C)} 箱' in p.locator('#result').inner_text()
   assert p.locator('#boxes .card').count()==3 and p.locator('#boxes .card').last.locator('.bin').count()==R.optimum(a,C)
  p.fill('#a','10');p.fill('#c','5');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual inputs incl FF/FFD counterexamples and 12 bins, exact optimum, stale/invalid')
