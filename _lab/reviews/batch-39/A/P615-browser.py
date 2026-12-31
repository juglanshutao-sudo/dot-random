from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P615-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for i,k in [(0,4),(2,12),(3,32),(4,64)]:
   pg.locator('#set').select_option(str(i));pg.locator('#k').select_option(str(k));assert pg.locator('#v path').count()==0
   pg.locator('#run').click();pts=[[int(x) for x in q] for q in pg.evaluate('i=>S.datasets[i].p',i)];q=R.ref(pts,k);lo=np.min(pts,axis=0);hi=np.max(pts,axis=0);s=min(460/max(1,hi[0]-lo[0]),320/max(1,hi[1]-lo[1]));mid=(lo+hi)/2
   for id,key in [('v','vw'),('r','rdp')]:
    a=q[key];txt=pg.locator('#'+id+'m').inner_text();vals=list(map(float,re.findall(r'\d+(?:\.\d+)?',txt)));assert np.allclose(vals,[k,a['max'],a['mean'],q['originalCross'],a['cross'],a['checks']],rtol=0,atol=.0000051)
    path=pg.locator('#'+id+' path').nth(1).get_attribute('d');xy=np.array([list(map(float,v.split())) for v in re.findall(r'[ML]([^ML]+)',path)]);expect=(np.array(pts)[a['keep']]-mid)*[s,-s]+[260,190];assert np.allclose(xy,expect,rtol=0,atol=1e-10)
  print('PASS actual offline',w,'four budgets/datasets, actual kept SVG coords/metric labels/crossing counts, stale')
