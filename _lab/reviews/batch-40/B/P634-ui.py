from native import *
from PIL import Image
import numpy as np,io
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P634-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  count=0
  for W,H,U,C in [(80,40,'objectBoundingBox','userSpaceOnUse'),(120,60,'userSpaceOnUse','objectBoundingBox'),(120,40,'objectBoundingBox','objectBoundingBox')]:
   for id,v in [('w',W),('h',H),('u',U),('c',C)]:p.select_option('#'+id,str(v))
   r=p.evaluate('record');assert r['unit']==(2 if U=='objectBoundingBox'else 1)and r['contentUnit']==(2 if C=='objectBoundingBox'else 1)
   l=p.locator('#scene');s=l.get_attribute('style')
   try:
    l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
    im=np.asarray(Image.open(io.BytesIO(l.screenshot())).convert('RGB'));assert im.shape==(155,220,3)
    for box in r['boxes']:count+=R.check(im,box,r)
   finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",s)
  done(p,e,req,w,f'3 actual parameter combinations, six rectangles, {count} interior native pixels, integer-origin fixture restored')
