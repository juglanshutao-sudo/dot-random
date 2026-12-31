from native import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import io,numpy as np
R=SourceFileLoader('shadow',str(Path(__file__).with_name('P619-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for s,dx,blur in [('bars',104,0),('ring',92,3),('solid',104,0)]:
   p.select_option('#shape',s);p.select_option('#dx',str(dx));p.select_option('#blur',str(blur));el=p.locator('#box');el.scroll_into_view_if_needed();box=el.bounding_box()
   assert p.locator('#drop svg').evaluate('e=>getComputedStyle(e).filter').startswith('drop-shadow')
   assert p.locator('#box svg').evaluate('e=>getComputedStyle(e).boxShadow')!='none'
   for mode in ['box','drop']:
    p.evaluate('a=>apply("box",...a)',[mode,s,dx,blur]);assert el.bounding_box()==box
    im=Image.open(io.BytesIO(el.screenshot(animations='disabled'))).convert('RGB');R.check(im,s,mode,blur)
   p.evaluate('a=>apply("box","box",...a)',[s,dx,blur])
  done(p,e,req,w,'3 fresh native shape/dx/blur states, 6 same-origin actual raster captures, geometry/energy and live lane styles')
