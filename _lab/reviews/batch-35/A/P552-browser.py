from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P552-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for a,r,t in [([0,90,180,270],2,1),([0,12,48,299],.5,.6),([0,10,12,28],6,1.4),([0,45,205,359],5.5,1)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#plot line").length)throw Error("stale");document.getElementById("run").click()}',dict(b=a[1],c=a[2],d=a[3],r=r,t=t))
   ref=R.ref(a,r,t);got=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert np.allclose(got,ref[3:5],atol=.00000051,rtol=0)
   lines=pg.locator('#plot line').evaluate_all('(xs)=>xs.map(e=>["x1","y1","x2","y2"].map(k=>+e.getAttribute(k)))');assert len(lines)==6
   for (x1,y1,x2,y2),d in zip(lines,ref[0]+ref[1]):assert abs(math.hypot(x1-x2,y1-y2)*r/135-d)<1e-11
  pg.locator('#square').click();assert '共圆' in pg.locator('#status').inner_text()
  pg.locator('#off').click();assert '不在圆上' in pg.locator('#status').inner_text();assert float(pg.locator('#metrics b').nth(1).inner_text())>float(pg.locator('#metrics b').first.inner_text())
  pg.locator('#b').fill('359');pg.locator('#run').click();assert '请保持' in pg.locator('#status').inner_text() and pg.locator('#plot line').count()==0
  print('PASS actual offline',w,'four independent angle/radius cases, six rendered lengths, square/off preset, invalid/stale')
