from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P632-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  types=pg.locator('#type option').evaluate_all('(xs)=>xs.map(e=>e.value)')
  for t in types:
   pg.locator('#type').select_option(t);model=pg.evaluate('()=>[p,q,r]');R.dualcheck(model[0],model[1]);R.dualcheck(model[1],model[2])
   for mode in ['face','vertex']:
    modes=pg.locator('#mode option').evaluate_all('(xs)=>xs.map(e=>e.value)');actual=mode if mode in modes else next(m for m in modes if m!='face')
    pg.locator('#mode').select_option(actual);k=pg.locator('#item option').count()-1;pg.locator('#item').select_option(str(k))
    pg.evaluate('()=>{for(let [id,v] of [["yaw",71],["pitch",-13]]){let e=document.getElementById(id);e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}}')
    a=float(pg.locator('#yaw').input_value());b=float(pg.locator('#pitch').input_value())
    for j,id in enumerate(['p','q']):
     v=R.project(model[j]['v'],a,b);circs=np.array(pg.locator('#'+id+' circle').evaluate_all('(xs)=>xs.map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy"),+e.getAttribute("r")])'));assert np.allclose(circs[:,:2],v,atol=1e-10)
     selectedFace=(j==0 and mode=='face') or (j==1 and mode!='face')
     if selectedFace:
      points=pg.locator('#'+id+' polygon').get_attribute('points');xy=np.array([list(map(float,q.split(','))) for q in points.split()]);assert np.allclose(xy,v[model[j]['f'][k]],atol=1e-10)
     else:assert np.where(circs[:,2]==7)[0].tolist()==[k]
     assert pg.locator('#'+id+' line').count()==len(model[j]['e'])
   assert 'V−E+F = 2' in pg.locator('#stats').inner_text()
  pg.locator('#reset').click();assert pg.locator('#yaw').input_value()=='35'
  print('PASS actual offline',w,'3 solids ×2 incidence modes, actual projected vertices/edges/highlight face/vertex, rotation/reset')
