from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P657-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,N in [(0,16),(123.4,64),(179.5,1024)]:
   p.fill('#a',str(a));p.select_option('#N',value=str(N));assert p.locator('#metrics b').count()==0;p.click('#solve')
   q=R.ref(a,N);r=R.ref(a,4096);x=r['exact'];ex=[q['exact'],x,100*(x-1)/x,100*(x-r['s6'])/x]
   assert all(abs(float(v)-y)<=max(1e-9,abs(y)*6e-6)for v,y in zip(p.locator('#metrics b').all_inner_texts(),ex))
   assert p.locator('#approx tr').count()==4 and p.locator('#chart polyline').count()==5
  p.fill('#a','180');p.click('#solve');assert p.locator('#metrics b').count()==0;p.click('#reset');assert p.locator('#rows tr').count()==4
  done(p,e,req,w,'3 amplitude/grid inputs including zero/near-separatrix, computed ratio/error, stale invalid/reset')
