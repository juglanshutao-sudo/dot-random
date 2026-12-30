from native import *
import io,numpy as np
from PIL import Image
from importlib.machinery import SourceFileLoader
V=SourceFileLoader('oracle',str(Path(__file__).with_name('P523-oracle.py'))).load_module()
def parse(s):return [int(s[i:i+2],16) for i in [1,3,5]]
with pages() as b:
 for width in [1440,320]:
  p,e,req=open_page(b,width);tested=excluded=0
  for a,c,w in [('#000000','#FFFFFF',50),('#331122','#ccddee',17),('#ffaa00','#1177aa',65),('#224466','#eeddcc',0),('#a32323','#1043ee',100)]:
   p.fill('#a',a);p.fill('#b',c);p.fill('#weight',str(w));assert p.locator('#out').is_hidden();p.click('#run');assert p.locator('#out').is_visible()
   for i,s in enumerate(['srgb','srgb-linear','oklab']):
    im=Image.open(io.BytesIO(p.locator('#mix'+str(i)).screenshot())).convert('RGB');actual=np.array(im.getpixel((im.width//2,im.height//2)))
    inside=V.verify(parse(a),parse(c),w/100,s,actual);tested+=inside;excluded+=not inside
  p.fill('#a','bad');p.click('#run');assert p.locator('#out').is_hidden()
  done(p,e,req,width,f'5 fresh visible UI native screenshots / {tested} in-gamut center comparisons; {excluded} explicitly excluded')
