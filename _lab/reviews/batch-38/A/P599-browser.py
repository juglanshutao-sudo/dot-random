from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P599-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for k,n in [(1,8),(5,64),(0,32),(4,16)]:
   pg.locator('#set').select_option(str(k));pg.locator('#n').select_option(str(n));assert pg.locator('#metrics > div').count()==0
   pg.locator('#run').click()
   # read original authored input from dataset definition, but not candidate metrics.
   pts=pg.evaluate('k=>C.datasets[k].p',k)
   ex=[R.metric(pts,a,n) for a in [0,.5]];allp=np.vstack([pts]+[r[0] for v,rs in ex for r in rs]);lo=allp.min(axis=0);hi=allp.max(axis=0)
   s=min(570/max(.01,hi[0]-lo[0]),310/max(.01,hi[1]-lo[1]));mid=(lo+hi)/2
   for i,tx in enumerate(pg.locator('#metrics > div').all_inner_texts()):
    got=list(map(float,re.findall(r'\d+\.\d+',tx)));assert np.allclose(got,ex[i][0],rtol=0,atol=.00000051)
   paths=pg.locator('#plot path').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("d"))')[1:];assert len(paths)==2*(len(pts)-3)
   curves=[r[0] for v,rs in ex for r in rs]
   for path,ds in zip(paths,curves):
    x=np.array([list(map(float,xy.split())) for xy in re.findall(r'[ML]([^ML]+)',path)]);ref=(ds-mid)*[s,-s]+[325,190];assert np.allclose(x,ref,rtol=0,atol=.00501)
  print('PASS actual offline',w,'four datasets/resolutions incl near-repeat and collinear, 513 dense SVG path coords per segment, metrics/stale')
