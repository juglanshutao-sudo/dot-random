from native import *
from importlib.machinery import SourceFileLoader
import io,numpy as np
from PIL import Image
R=SourceFileLoader('mask',str(Path(__file__).with_name('P587-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,pair in [(.5,1),(.25,0),(1,1)]:
   p.select_option('#a',str(a));p.select_option('#pair',str(pair));rows=p.evaluate('records');assert len(rows)==8
   assert p.locator('#alphaLayer').evaluate('e=>getComputedStyle(e).maskMode')=='alpha' and p.locator('#lumLayer').evaluate('e=>getComputedStyle(e).maskMode')=='luminance'
   el=p.locator('#alpha');layer=p.locator('#alphaLayer');el.scroll_into_view_if_needed();box=el.bounding_box()
   for mode in ['alpha','luminance']:
    layer.evaluate('(e,m)=>e.style.maskMode=m',mode);assert el.bounding_box()==box
    im=Image.open(io.BytesIO(el.screenshot(animations='disabled'))).convert('RGB');W,H=im.size
    for i,x in enumerate(rows):
     k,ref=R.expected(x['color'],a,pair,mode);actual=np.array(im.getpixel((int((i+.5)*W/8),H//2)))
     assert max(abs(actual-ref))<=3,(w,a,pair,mode,i,actual,ref)
   layer.evaluate("e=>e.style.maskMode='alpha'")
  done(p,e,req,w,'3 fresh opacity/color pair configs, 48 actual same-origin alpha/luminance strip pixels and both lane properties')
