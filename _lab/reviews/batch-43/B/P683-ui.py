from native import *
from PIL import Image
import io
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P683-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  for d in [1,2]:
   p=b.new_page(viewport={'width':w,'height':844},device_scale_factor=d,offline=True);e=[];req=[];p.on('pageerror',lambda x:e.append(str(x)));p.on('request',lambda x:req.append(x.url)if x.url.startswith(('http://','https://'))else None);p.goto(Path('index.html').resolve().as_uri());l=p.locator('#stage');style=l.get_attribute('style')
   try:
    l.evaluate("e=>{e.style.position='fixed';e.style.left='0';e.style.top='0';e.style.zIndex='9999';e.style.outline='none'}")
    for x,W,border,m in [(0,20,0,'left'),(.25,20.5,.5,'left'),(.75,20,1.5,'translate'),(.5,20.5,1,'translate')]:
     for id,v in [('x',x),('w',W),('border',border),('method',m)]:p.select_option('#'+id,value=str(v))
     r=p.evaluate('record');assert [r[k]for k in ['x','w','border','method','dpr']]==[x,W,border,m,d];im=Image.open(io.BytesIO(p.screenshot(clip={'x':0,'y':0,'width':64,'height':40}))).convert('RGB');assert im.size==(64*d,40*d)
     row=[im.getpixel((i,20*d))for i in range(64*d)];edge,mix,_=R.stats(r,row);print(w,d,x,W,border,m,'edge',edge,'mixed',mix,flush=True)
   finally:l.evaluate("(e,s)=>{if(s===null)e.removeAttribute('style');else e.setAttribute('style',s)}",style)
   done(p,e,req,w,f'DPR{d} 4 actual position/border/width modes, native pixel scanline bounds/color widths, restored origin')
