from native import *
import io,math,numpy as np
from PIL import Image
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for sx,sy,sw,d in [(200,50,8,'h'),(50,200,10,'v'),(100,100,4,'h')]:
   z=p.evaluate('a=>preset(a)',[sx,sy,sw,d])
   coords=p.evaluate('''()=>['normal','constant'].map(id=>{let b=document.getElementById(id).getBoundingClientRect();return [Math.round(scrollX+b.left),Math.round(scrollY+b.top),Math.round(scrollX+b.right),Math.round(scrollY+b.bottom)]})''')
   im=Image.open(io.BytesIO(p.screenshot(full_page=True,animations='disabled'))).convert('RGB')
   for j,q in enumerate(z['res']):
    crop=im.crop(coords[j]);arr=np.asarray(crop,dtype=float)[3:-3,3:-3,0]
    alpha=np.clip((255-arr)/220,0,1)
    k=q['k'];et=sw if q['id']=='constant' else sw*(sy if d=='h' else sx)*k/100;el=(sx if d=='h' else sy)*k
    thick=alpha.sum()/el
    proj=alpha.sum(axis=0 if d=='h' else 1);occupied=np.flatnonzero(proj>.05);length=occupied[-1]-occupied[0]+1
    assert abs(thick-et)<=1.5 and abs(length-el)<=2.5,(w,sx,sy,sw,d,q,thick,length,et,el)
  p.fill('#sw','0');assert p.locator('#out').is_hidden()
  done(p,e,req,w,'3 fresh visible stroke geometry states /6 screenshot cross-sections incl anisotropic and scaled viewport')
