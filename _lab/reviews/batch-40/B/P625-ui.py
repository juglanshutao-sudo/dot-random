from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P625-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for pe,n in [(16,8),(99,8),(0.5,64)]:
   p.fill('#Pe',str(pe));p.select_option('#N',str(n));assert p.locator('#metrics b').count()==0;p.click('#solve')
   c,u,x=R.ref(pe,n);v=p.locator('#metrics b').all_inner_texts();expected=[pe/n,max(abs(a-b)for a,b in zip(c,x)),max(abs(a-b)for a,b in zip(u,x))]
   for z,y in zip(v,expected):assert abs(float(z)-y)<=max(1e-10,abs(y)*6e-5),(v,expected)
   assert v[3]==('是' if any(c[i]<c[i-1]-1e-10 for i in range(1,len(c)))else'否')
  p.fill('#Pe','-1');p.click('#solve');assert p.locator('#metrics b').count()==0;p.click('#reset');assert p.locator('#rows tr').count()==6
  done(p,e,req,w,'three independent Pe/grid, stale, invalid and reset')
