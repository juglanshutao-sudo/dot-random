from native import *
from PIL import Image
from importlib.machinery import SourceFileLoader
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P666-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for L,W in [(0,24),(40,8),(100,16)]:
   p.select_option('#len',value=str(L));p.select_option('#w',value=str(W))
   for c in ['butt','round','square']:
    l=p.locator('#'+c);s=l.get_attribute('style');assert l.locator('path').evaluate("e=>[e.getTotalLength(),getComputedStyle(e).strokeLinecap]")==[L,c]
    try:
     l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
     a=np.array(Image.open(io.BytesIO(l.screenshot())).convert('RGB'));assert a.shape==(60,220,3);R.check(a,L,W,c)
    finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",s)
  done(p,e,req,w,'3 actual lengths/widths x three actual lanes, native pixels bbox and coverage, getTotalLength/cap, restored fixture')
