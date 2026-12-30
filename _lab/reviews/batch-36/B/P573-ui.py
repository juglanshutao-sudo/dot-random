from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('tsp',str(Path(__file__).with_name('P573-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[(0,0),(3,0),(0,4)],[(0,0),(2,0),(2,2),(0,2)],[(0,0),(5,2),(7,6),(2,9),(1,5),(6,9),(9,1),(0,8),(11,2),(8,11)]]:
   p.fill('#a','\n'.join(' '.join(map(str,q))for q in a));assert p.locator('#graphs svg').count()==0
   p.click('#go');v,_=R.best(a);assert '最优 '+f'{v:.4f}' in p.locator('#result').inner_text()
   assert p.locator('#graphs svg').count()==2 and p.locator('#graphs circle').count()==2*len(a)
  p.fill('#a','0 0\n0 0\n1 1');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 fresh actual Euclidean tours incl triangle/square/max10, optimum/vectorized permutations, stale/invalid')
