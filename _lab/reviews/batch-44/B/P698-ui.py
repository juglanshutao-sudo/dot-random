from native import *
from PIL import Image
from importlib.machinery import SourceFileLoader
import io,numpy as np
R=SourceFileLoader('R',str(Path(__file__).with_name('P698-oracle.py'))).load_module()
with pages()as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w);l=p.locator('svg');s=l.get_attribute('style')
  try:
   l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.background='white'}")
   for W,fu,pu,region in [(40,'bbox','user','tight'),(80,'user','bbox','tight'),(60,'bbox','bbox','wide'),(80,'user','user','wide')]:
    for id,v in [('w',W),('fu',fu),('pu',pu),('region',region)]:p.select_option('#'+id,value=str(v))
    a=p.evaluate('record');assert [a[k]for k in ['w','fu','pu','region']]==[W,fu,pu,region]
    image=np.array(Image.open(io.BytesIO(p.screenshot(clip={'x':0,'y':0,'width':200,'height':100}))).convert('RGB'));R.check(a,image[:,:,0]<128)
    assert p.locator('#f').evaluate('e=>[e.filterUnits.baseVal,e.primitiveUnits.baseVal]')==[2 if fu=='bbox'else 1,2 if pu=='bbox'else 1]
  finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",s)
  done(p,e,req,w,'4 actual filter/primitive units and regions, 80000 native raster pixel classifications exact, actual enum values and restored origin')
