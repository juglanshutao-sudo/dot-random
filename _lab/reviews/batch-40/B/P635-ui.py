from native import *
from PIL import Image
import io
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P635-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,m,k in [(.25,'multiply',1),(.5,'screen',0),(1.,'normal',1)]:
   p.select_option('#a',str(a).rstrip('0').rstrip('.') if a==1 else str(a));p.select_option('#mode',m);p.select_option('#pair',str(k))
   for id,iso in [('auto',False),('isolate',True)]:
    l=p.locator('#'+id);style=l.get_attribute('style')
    assert l.locator('.group').evaluate('e=>getComputedStyle(e).isolation')==('isolate'if iso else'auto')
    assert l.locator('.overlay').evaluate('e=>getComputedStyle(e).mixBlendMode')==m
    try:
     l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
     im=Image.open(io.BytesIO(l.screenshot())).convert('RGB');iw,ih=im.size
     for i,s in enumerate([[245,50,35],[35,175,224],[255,255,255],[0,0,0]]):
      for inside,y in [(False,20),(True,60)]:
       actual=im.getpixel((int((i+.5)*iw/4),y));ex=R.ref(s,R.pairs[k][inside],a,m,iso,inside);assert max(abs(v-z)for v,z in zip(actual,ex))<=3,(w,id,a,m,k,i,inside,actual,ex)
    finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",style)
  done(p,e,req,w,'fresh 48 native RGB samples actual two lanes; computed styles; integer origin measurement restored')
