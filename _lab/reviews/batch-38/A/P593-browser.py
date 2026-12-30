from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P593-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for mode,a,pow,N in [('sqrt',0,2,4096),('log',3,4,16),('sqrt',2.73,4,256),('log',.37,2,1024)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics b").length)throw Error("stale");document.getElementById("solve").click()}',dict(mode=mode,a=a,p=pow,N=N))
   ex,d,t=R.ref(mode,a,pow,N);vals=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert np.allclose(vals,[ex,d,t,abs(t-ex)],rtol=6e-5,atol=1e-13)
   rows=pg.locator('#rows tr').all_inner_texts();assert len(rows)==5;errs=[]
   for row in rows:
    n,ed,et,*_=row.split();ex,d,t=R.ref(mode,a,pow,int(n));expect=[abs(d-ex),abs(t-ex)];assert np.allclose([float(ed),float(et)],expect,rtol=6e-5,atol=1e-13);errs.append(expect)
   assert pg.locator('#chart polyline').count()==2 and pg.locator('#chart circle').count()==10
  pg.locator('#a').fill('4');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text();pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'four cases incl exact constant result, rows all grid sizes, plot/stale/invalid/reset')
