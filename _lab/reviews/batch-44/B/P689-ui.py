from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P689-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for q,n in [(0,8),(3.831706,32),(15.7,128)]:
   p.fill('#q',str(q));p.select_option('#n',value=str(n));assert p.locator('#metrics b').count()==0;p.click('#solve');r=R.ref(q,n);ex=[r['a'],r['b'],r['I'],abs(r['I']-r['J'])]
   assert all(abs(float(v)-x)<=max(1e-10,abs(x)*6e-5)for v,x in zip(p.locator('#metrics b').all_inner_texts(),ex))
   assert p.locator('#rows tr').count()==5 and p.locator('#chart polyline').count()==2
  p.fill('#q','17');p.click('#solve');assert p.locator('#metrics b').count()==0;p.click('#reset');assert p.locator('#rows tr').count()==5
  done(p,e,req,w,'3 native q/n controls incl axis/first zero/high q, amplitudes/intensity/error, stale invalid/reset')
