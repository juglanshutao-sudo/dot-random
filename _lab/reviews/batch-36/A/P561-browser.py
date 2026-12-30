from common import *
from importlib.machinery import SourceFileLoader
import numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P561-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for r,lam,n,m,t in [(1,700,1,50,'bright'),(1000,400,1.5,1,'dark'),(17.3,452.3,1.3,19,'bright'),(33,600,1.4,44,'dark')]:
   pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics b").length)throw Error("stale");document.getElementById("solve").click()}',dict(R=r,lam=lam,n=n,m=m,type=t))
   _,ex,pa,rel,ang=R.ref(r,lam,n,m,t);got=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert np.allclose(got,[ex,pa,rel*100,ang],rtol=6e-6,atol=1e-14)
   rows=[list(map(float,row.split())) for row in pg.locator('#rows tr').all_inner_texts()]
   for i,b,c,d in rows:
    _,a0,b0,e0,_=R.ref(r,lam,n,int(i),t);assert np.allclose([b,c,d],[a0,b0,e0*100],rtol=6e-6,atol=1e-14)
   circs=pg.locator('#chart circle').evaluate_all('(xs)=>xs.map(e=>+e.getAttribute("r"))');assert len(circs)==2*(m+1)
   for i in range(1,m+1):
    _,a0,b0,_,_=R.ref(r,lam,n,i,t);assert abs(circs[i]-120*a0/pa)<1e-10 and abs(circs[m+1+i]-120*b0/pa)<1e-10
  pg.locator('#R').fill('0');pg.locator('#solve').click();assert '范围' in pg.locator('#status').inner_text();pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  print('PASS actual offline',w,'4 cases with boundary/variable refractive index, all ring radii and table, stale/invalid/reset')
