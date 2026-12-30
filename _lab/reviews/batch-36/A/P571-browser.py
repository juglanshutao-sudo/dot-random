from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re
R=SourceFileLoader('R',str(Path(__file__).with_name('P571-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for vw in [320,1440]:
 with page_at(p,vw) as pg:
  for s in [.5,2,.75,1.5,1,1.25]:
   pg.locator('#scale').select_option(str(s))
   for o in ['end','start','center']:
    pg.locator('#origin').select_option(o)
    for m in ['zoom','transform']:
     raw=pg.locator('#'+m).evaluate('''q=>{let a=q.getBoundingClientRect(),t=q.querySelector('.target'),b=t.getBoundingClientRect(),c=q.querySelector('.sibling').getBoundingClientRect(),css=getComputedStyle(t);return [[b.x-a.x,b.y-a.y,b.width,b.height],[t.offsetWidth,t.offsetHeight],c.x-a.x,[a.width,a.height],css.zoom,css.transform,css.transformOrigin]}''')
     exp=R.ref(s,o,m);assert all(np.allclose(a,b,rtol=0,atol=.05) for a,b in zip(raw[:4],exp))
     assert float(raw[4])==(s if m=='zoom' else 1) and (raw[5]=='none')==(m=='zoom')
     shown=list(map(float,re.findall(r'-?\d+\.\d+',pg.locator('#'+m+'Result').inner_text())))
     expected=[*exp[0],*exp[1],exp[2],*exp[3]];assert np.allclose(shown,expected,atol=.00501,rtol=0)
  pg.locator('#batch').click();assert pg.locator('#table tr').count()==36
  print('PASS actual offline',vw,'all 36 direct native target/sibling/parent geometries, styles/offset/live metrics/matrix')
