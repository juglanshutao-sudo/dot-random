from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P545-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for mode,tau,omega,N in [(1,.2,.2,16),(2,.2,10,256),(2,3,.7,64),(2,1.73,4.2,16)]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#rows tr").length)throw Error("stale");document.getElementById("solve").click()}',dict(mode=mode,tau=tau,w=omega,N=N))
   e,b,s,q=R.ref(mode,tau,omega,N)
   vals=np.array(list(map(float,pg.locator('#metrics b').all_inner_texts())));assert np.allclose(vals,[e.real,-e.imag,q.real,-q.imag],rtol=6e-6)
   rows=[list(map(float,row.split())) for row in pg.locator('#rows tr').all_inner_texts()];assert len(rows)==3
   for n,re,loss,err in rows:
    ex,b,s,pr=R.ref(mode,tau,omega,int(n));assert np.allclose([re,loss,err],[pr.real,-pr.imag,abs(pr-ex)],rtol=6e-6,atol=1e-10)
   assert pg.locator('#chart polyline').count()==2
  pg.locator('#w').fill('11');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text()
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'four cases, FFT reference metrics and rows, charts stale invalid reset')
