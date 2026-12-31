from native import *
from PIL import Image
from importlib.machinery import SourceFileLoader
import numpy as np,io
R=SourceFileLoader('R',str(Path(__file__).with_name('P667-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for pat,s in [(0,12),(1,17),(2,64),(0,67)]:
   p.select_option('#pattern',value=str(pat));p.select_option('#size',value=str(s));assert p.evaluate('record')==dict(p=pat,s=s)
   for mode in ['auto','pixelated']:
    l=p.locator('#'+mode);style=l.get_attribute('style');assert l.evaluate('e=>getComputedStyle(e).imageRendering')==mode
    p.wait_for_function("id=>document.getElementById(id).complete&&document.getElementById(id).naturalWidth===4",arg=mode)
    try:
     l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
     a=np.array(Image.open(io.BytesIO(l.screenshot())).convert('RGB'));assert a.shape==(s,s,3);v=R.check(a,pat,s,mode);print(w,pat,s,mode,'stats',v,flush=True)
    finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",style)
  done(p,e,req,w,'4 actual render configs x both true DOM lanes, exact integer replicates and native measured noninteger palette counts, restored integer-origin')
