from native import *
from importlib.machinery import SourceFileLoader
from PIL import Image
import io,numpy as np
R=SourceFileLoader('gradient',str(Path(__file__).with_name('P618-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  p.locator('#scene').evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
  for W,left,pal,mode in [(80,80,1,'objectBoundingBox'),(120,20,0,'userSpaceOnUse'),(120,80,1,'userSpaceOnUse')]:
   p.select_option('#width',str(W));p.select_option('#left',str(left));p.select_option('#palette',str(pal));p.select_option('#mode',mode)
   z=p.evaluate('record');assert z['unit']==(2 if mode=='objectBoundingBox'else 1)
   im=Image.open(io.BytesIO(p.locator('#scene').screenshot(animations='disabled'))).convert('RGB');assert im.size==(220,150)
   for box in z['boxes']:
    for f in [.13,.47,.86]:
     xy=(int(box['x']+f*box['w']),int(box['y']+box['h']/2));assert max(abs(np.array(im.getpixel(xy))-R.pred(z,box,xy)))<=3
   assert p.locator('#rows tr').count()==6 and z['boxes'][1]['x']==left and z['boxes'][1]['w']==W
  p.locator('#scene').evaluate("e=>e.removeAttribute('style')")
  done(p,e,req,w,'3 fresh gradient units/rect/palette inputs, 18 actual center-ish pixels by independent x-coordinate/color interpolation')
