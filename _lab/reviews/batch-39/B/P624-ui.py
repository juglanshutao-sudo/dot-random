from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('tree',str(Path(__file__).with_name('P624-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,W in [([-1],[-8]),([-1,3,0,2],[1,-9,8,6]),([-1]+list(range(13)),[1000]*14)]:
   p.fill('#a','\n'.join(f'{v} {x}'for v,x in zip(a,W)));assert p.locator('#graph svg').count()==0;p.click('#go')
   v,k,i,e0=R.ref(a,W);assert f'最大总权 {v}' in p.locator('#result').inner_text()
   assert list(map(int,p.locator('#table td:nth-child(4)').all_inner_texts()))==i and list(map(int,p.locator('#table td:nth-child(5)').all_inner_texts()))==e0
  p.fill('#a','-1 1\n2 3\n1 2');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual negative singleton/non-topological/chain14, independent every subtree include/exclude, stale/invalid cycle')
