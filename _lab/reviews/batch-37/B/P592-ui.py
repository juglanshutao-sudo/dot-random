from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('postman',str(Path(__file__).with_name('P592-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for n,a in [(2,[(0,1,1000)]),(3,[(0,1,2),(1,2,3),(0,2,4)]),(4,[(0,1,2),(0,2,3),(0,3,5),(1,2,10)])]:
   p.fill('#n',str(n));p.fill('#a','\n'.join(' '.join(map(str,x))for x in a));assert not p.locator('#route').inner_text()
   p.click('#go');records=[dict(u=u,v=v,w=w0)for u,v,w0 in a];v=R.walk(n,records)
   assert f'最小闭环 {v}' in p.locator('#result').inner_text()
   route=list(map(int,p.locator('#route').inner_text().split(' → ')));assert route[0]==route[-1]==0
   costs={tuple(sorted((u,v))):w0 for u,v,w0 in a};assert sum(costs[tuple(sorted((u,v)))]for u,v in zip(route,route[1:]))==v
  p.fill('#n','3');p.fill('#a','0 1 1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 actual graph inputs incl single edge, Euler and odd duplication; independent edge-state optimum and drawn route, disconnected invalid')
