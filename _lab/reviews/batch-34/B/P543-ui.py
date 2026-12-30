from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('tri',str(Path(__file__).with_name('P543-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[(0,0),(4,0),(0,3)],[(0,0),(3,0),(3,4),(0,4)],[(0,0),(0,3),(2,5),(5,3),(5,0)]]:
   p.fill('#a','\n'.join(' '.join(map(str,v)) for v in a));assert p.locator('#graphs svg').count()==0
   p.click('#go');assert '最优 '+format(R.oracle(a),'.4f') in p.locator('#result').inner_text()
   assert p.locator('#graphs svg').count()==2 and p.locator('#graphs svg line').count()==2*(len(a)-3)
  p.fill('#a','0 0\n1 0\n2 0');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'3 fresh polygons triangle/square/clockwise convex, actual diagonal witness/optimum and invalid collinear')
