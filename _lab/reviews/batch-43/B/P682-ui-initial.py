from native import *
from PIL import Image
from importlib.machinery import SourceFileLoader
import io
R=SourceFileLoader('R',str(Path(__file__).with_name('P682-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w);l=p.locator('svg');style=l.get_attribute('style');total=0
  try:
   l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.background='white'}")
   for L,c,d in [(60,180,5),(180,30,15),(120,60,10),(120,180,10)]:
    for id,v in [('length',L),('cal',c),('dash',d)]:p.select_option('#'+id,value=str(v))
    r=p.evaluate('record');assert [r[k]for k in ['length','cal','dash']]==[L,c,d];assert p.locator('#path').evaluate('e=>[e.getTotalLength(),e.pathLength.baseVal.value]')==[L,c]
    im=Image.open(io.BytesIO(p.screenshot(clip={'x':0,'y':0,'width':200,'height':60}))).convert('RGB');total+=R.check(r,[im.getpixel((x,20))[0]for x in range(200)])
  finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",style)
  done(p,e,req,w,f'4 native dash configs direct getTotalLength/pathLength; {total} checked raster pixel centers; measurement fixture restored')
