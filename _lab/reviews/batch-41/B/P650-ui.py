from native import *
from PIL import Image
from importlib.machinery import SourceFileLoader
import io
R=SourceFileLoader('R',str(Path(__file__).with_name('P650-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for W,H,m,c in [(60,60,'meet',1),(100,40,'none',0),(100,60,'meet',0)]:
   for id,v in [('w',W),('h',H),('par',m),('color',c)]:p.select_option('#'+id,value=str(v))
   r=p.evaluate('record');assert (r['w'],r['h'],r['m'],r['p'])==(W,H,m,c)
   l=p.locator('#scene');style=l.get_attribute('style')
   try:
    l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
    im=Image.open(io.BytesIO(l.screenshot())).convert('RGB');assert im.size==(220,160)
    for id in ['u1','u2']:
     ex=R.bbox(r,id);v=p.locator('#'+id).evaluate("e=>{let b=e.getBBox();return [b.x,b.y,b.width,b.height]}");assert v==ex
     x,y,ww,hh=ex
     for f in [.25,.75]:assert list(im.getpixel((int(x+f*ww),int(y+hh/2))))==R.rgb(c,f)
   finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",style)
  done(p,e,req,w,'3 actual native symbol/use configs, 12 exact RGB samples and direct bbox, integer-origin fixture restored')
