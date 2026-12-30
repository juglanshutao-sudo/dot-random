from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P573-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for pts in [[[0,0],[1,0],[1,1],[0,1]],[[0,0],[10,0],[20,0],[-10,0]],[[10000,10000],[-10000,10000],[10000,-10000],[-10000,-10000]],[[i,((i*7+2)**2)%19] for i in range(10)]]:
   pg.locator('#a').fill('\n'.join(' '.join(map(str,q)) for q in pts));assert pg.locator('#graphs svg').count()==0;pg.locator('#go').click()
   d,opt,nn,nc=R.ref(pts);vals=list(map(float,re.findall(r'\d+\.\d+',pg.locator('#result').inner_text())));assert np.allclose(vals,[opt,nc,opt],rtol=0,atol=.000051)
   for i,card in enumerate(pg.locator('#graphs > .card').all()):
    route=list(map(int,re.findall(r'\d+',card.inner_text().splitlines()[-1])));assert route[0]==route[-1]==0 and sorted(route[:-1])==list(range(len(pts)))
    assert abs(d[route[:-1],route[1:]].sum()-(opt if i==0 else nc))<1e-8
    if i==1:assert route==nn
    vis=card.locator('circle').evaluate_all('(xs)=>xs.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
    path=[list(map(float,q.split(','))) for q in card.locator('polyline').get_attribute('points').split()]
    assert np.allclose(path,[vis[k] for k in route])
   assert int(pg.locator('#metrics b').last.inner_text())==math.factorial(len(pts)-1)
  pg.locator('#a').fill('1 1\n1 1\n2 2');pg.locator('#go').click();assert pg.locator('#err').inner_text() and pg.locator('#graphs svg').count()==0
  print('PASS actual offline',w,'four independent routes incl n10 and boundary coords, SVG path/cost/counter and stale/duplicate')
