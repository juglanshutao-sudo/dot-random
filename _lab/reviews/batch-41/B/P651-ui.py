from native import *
from PIL import Image
import io
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P651-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a,pal in [(.25,2),(.75,1),(1,0)]:
   p.select_option('#alpha',value=str(a));p.select_option('#palette',value=str(pal))
   for id in ['group','child']:
    l=p.locator('#'+id);styles=l.get_attribute('style');expected=[str(a),'1'] if id=='group' else ['1',str(a)]
    actual=[l.locator('.container').evaluate('e=>getComputedStyle(e).opacity'),l.locator('.a').evaluate('e=>getComputedStyle(e).opacity')]
    assert actual==expected
    try:
     l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
     im=Image.open(io.BytesIO(l.screenshot())).convert('RGB');assert im.size==(224,80)
     for z,pt in zip(['background','A','overlap','B'],[(4,4),(40,40),(110,40),(185,40)]):
      ex=R.ref(pal,a,id,z);act=im.getpixel(pt);assert max(abs(x-y)for x,y in zip(ex,act))<=3,(w,id,a,pal,z,ex,act)
    finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",styles)
  done(p,e,req,w,'3 fresh configurations true two lanes, group/child computed opacity, 24 native RGB samples; restored integer-origin fixture')
