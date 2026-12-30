from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P529-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve(); cases=[(0,.05),(4,.025),(7.5,.0125),(1.5,.05)]
for w in [320,1440]:
 with page_at(p,w) as pg:
  pg.set_default_timeout(90000)
  for mu,h in cases:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#rows tr").length)throw Error("stale");document.getElementById("solve").click()}',{'mu':mu,'h':str(h).lstrip('0')})
   rows=[list(map(float,tr.split())) for tr in pg.locator('#rows tr').all_inner_texts()];assert len(rows)==3
   r=R.ref(mu); a=rows[-1];ev=r.t_events[0];assert abs(a[3]-(ev[-1]-ev[-2]))<.015 and np.linalg.norm(a[1:3]-r.sol(12))<.01
   assert pg.locator('#chart polyline').count()==1 and pg.locator('#phase polyline').count()==1
  pg.locator('#reset').click();assert pg.locator('#mu').input_value()=='4'
  print('PASS actual offline',w,'four parameter runs, independent fine period/state, chart/phase, stale, reset')
