from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P609-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for rho,z,N in [(0,-2,16),(.85,0,64),(1,-.15,256),(2.33,-1.2,1024)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics b").length)throw Error("stale");document.getElementById("solve").click()}',dict(rho=rho,z=z,N=N))
   v=R.midpoint(rho,z,N);fine=R.midpoint(rho,z,16384);got=list(map(float,pg.locator('#metrics b').all_inner_texts()))
   assert np.allclose(got[:3],[v[0],v[2],np.hypot(v[0],v[2])],rtol=6e-6,atol=1e-12) and abs(got[3]-np.linalg.norm((v-fine)[[0,2]]))<max(1e-11,.0006*got[3])
   for row in pg.locator('#rows tr').all_inner_texts():
    n,r,b,err=map(float,row.split());q=R.midpoint(rho,z,int(n));assert np.allclose([r,b],q[[0,2]],rtol=6e-6,atol=1e-12)
   line=pg.locator('#chart line').evaluate('e=>["x1","y1","x2","y2"].map(k=>+e.getAttribute(k))');vec=np.array(line[2:])-line[:2];want=42*v[[0,2]]*[1,-1]/np.linalg.norm(v[[0,2]]);assert np.allclose(vec,want,atol=1e-9)
  pg.locator('#rho').fill('1');pg.locator('#z').fill('0');pg.locator('#solve').click();assert '过近' in pg.locator('#status').inner_text()
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'axis, plane and signed z/near boundary, actual vector direction/labels/table, stale/exclusion/reset')
