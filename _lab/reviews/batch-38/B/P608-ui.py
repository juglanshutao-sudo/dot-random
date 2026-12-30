from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('reroot',str(Path(__file__).with_name('P608-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,a,root in [(1,[],0),(6,[(0,i)for i in range(1,6)],4),(40,[(i,i+1)for i in range(39)],39)]:
   p.fill('#n',str(n));p.fill('#a','\n'.join(f'{u} {v}'for u,v in a));p.fill('#root',str(root));assert p.locator('#table tr').count()==0
   p.click('#go');z=R.ref(n,a,root)
   assert f'最小距离和 {z["min"]}' in p.locator('#result').inner_text()
   for j,k in [(2,'parent'),(3,'size'),(4,'down'),(6,'ans'),(7,'bfs')]:
    assert list(map(int,p.locator(f'#table td:nth-child({j})').all_inner_texts()))==z[k]
   assert p.locator('#graph rect').count()==n
  p.fill('#n','3');p.fill('#a','0 1\n0 1');p.fill('#root','0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual singleton/star/chain40 at alternate roots, independent every table column, stale/invalid')
