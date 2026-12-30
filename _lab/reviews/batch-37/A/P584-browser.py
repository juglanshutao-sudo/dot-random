from common import *
from importlib.machinery import SourceFileLoader
import numpy as np,re,math
R=SourceFileLoader('R',str(Path(__file__).with_name('P584-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in [320,1440]:
 with page_at(p,w) as pg:
  for a,b,c,button in [(1,1,1,'#negative'),(1,1,.25,'#line'),(1,1,.1,'#positive'),(.7,2.5,.4,None),(5,.1,3.1,None)]:
   if button:pg.locator(button).click()
   else:
    pg.evaluate('v=>{for(let [id,x] of Object.entries(v)){let el=document.getElementById(id);el.value=String(x);el.dispatchEvent(new Event("input",{bubbles:true}))}if(document.querySelectorAll("#metrics div").length)throw Error("stale");document.getElementById("run").click()}',dict(a=a,b=b,c=c))
   rad=[a,b,c];ks,cen=R.ref(rad)
   rows=pg.locator('#metrics > div').all_inner_texts();assert len(rows)==2
   # real visible SVG in full-view mode reconstruct lengths from base radius known
   views=pg.locator('#view option').evaluate_all('(xs)=>xs.map(e=>e.value)')
   pg.locator('#view').select_option('all')
   q=pg.locator('#plot circle').evaluate_all('(xs)=>xs.map(e=>["cx","cy","r"].map(k=>+e.getAttribute(k)))');sc=q[0][2]/a;ox,oy=q[0][:2]
   assert np.allclose([[(x-ox)/sc,(oy-y)/sc] for x,y,r in q[:3]],cen,atol=1e-10)
   for i,k in enumerate(ks):
    nums=re.findall(r'[-+]?\d+(?:\.\d+)?(?:e[-+]\d+)?',rows[i]);assert math.isclose(float(nums[0]),k,rel_tol=6e-8,abs_tol=1e-10)
    if abs(k)<1e-8:assert '切线' in rows[i] and pg.locator('#plot line').count()==1
    else:
     t=1/k;assert math.isclose(float(nums[1]),t,rel_tol=6e-8)
     x,y,rr=q[3+i];center=np.array([(x-ox)/sc,(oy-y)/sc]);assert abs(rr/sc-abs(t))<1e-8 and np.allclose(np.linalg.norm(cen-center,axis=1),np.abs(np.array(rad)+t),rtol=1e-9,atol=1e-9)
   pg.locator('#view').select_option(views[0])
  pg.locator('#a').fill('0');pg.locator('#run').click();assert '请输入' in pg.locator('#status').inner_text() and pg.locator('#plot circle').count()==0
  print('PASS actual offline',w,'5 geometric cases incl line/external/enclosing, visible SVG full scale and metrics, invalid/stale/view')
