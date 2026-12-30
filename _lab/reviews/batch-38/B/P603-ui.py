from native import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import io,numpy as np
R=SourceFileLoader('blend',str(Path(__file__).with_name('P603-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,bg in [(1,1),(.25,2),(.5,0)]:
   p.select_option('#a',str(a));p.select_option('#b',str(bg));rows=p.evaluate('records')
   assert p.evaluate("['normal','multiply','screen'].map(id=>getComputedStyle(document.getElementById(id)).backgroundBlendMode)")==['normal','multiply','screen']
   el=p.locator('#normal');el.scroll_into_view_if_needed();box=el.bounding_box()
   for m in ['normal','multiply','screen']:
    el.evaluate('(e,m)=>e.style.backgroundBlendMode=m',m);assert el.bounding_box()==box
    im=Image.open(io.BytesIO(el.screenshot(animations='disabled'))).convert('RGB');W,H=im.size
    for i,z in enumerate(rows):
     c=np.array(im.getpixel((int((i+.5)*W/8),H//2)));v=R.pred(z['s'],bg,a,m);assert max(abs(c-v))<=3
   el.evaluate("e=>e.style.backgroundBlendMode='normal'")
  done(p,e,req,w,'3 fresh background/alpha choices, 72 actual same-origin blend pixels via native toggle, actual lane CSS')
