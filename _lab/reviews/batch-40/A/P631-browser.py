from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P631-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for n,t in [(16,'tiny'),(24,'ring'),(32,'edge')]:
   pg.locator('#n').select_option(str(n));pg.locator('#type').select_option(t);assert pg.locator('#step').is_disabled()
   pg.locator('#run').click()
   im=np.array(pg.locator('#orig').evaluate('e=>Array.from(e.getContext("2d").getImageData(0,0,e.width,e.height).data)')).reshape(-1,4);a=(im[:,0]==61).astype(int);z=R.ref(n,'zs',a);g=R.ref(n,'gh',a);M=max(len(z['frames']),len(g['frames']))-1
   for k in sorted({0,1,M//2,M}):
    pg.locator('#step').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',k)
    for id,mid,col,r in [('zs','zm',201,z),('gh','gm',36,g)]:
     x=np.array(pg.locator('#'+id).evaluate('e=>Array.from(e.getContext("2d").getImageData(0,0,e.width,e.height).data)')).reshape(-1,4);idx=min(k,len(r['frames'])-1);assert np.array_equal((x[:,0]==col).astype(int),r['frames'][idx])
     v=list(map(int,re.findall(r'\d+',pg.locator('#'+mid).inner_text())));m=r['metrics'][idx];assert v==[m['count'],m['components'],m['holes'],m['end'],m['isolated']]
   assert pg.locator('#next').is_disabled()
   pg.locator('#step').evaluate('e=>{e.value=0;e.dispatchEvent(new Event("input",{bubbles:true}))}');pg.locator('#next').click();assert pg.locator('#step').input_value()=='1'
  print('PASS actual offline',w,'three boundary/ring/tiny configs, all canvas pixels at sampled iterations, topology/end metrics, next/stale')
