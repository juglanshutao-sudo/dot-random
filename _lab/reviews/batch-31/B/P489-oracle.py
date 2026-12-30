from pathlib import Path
import random,os,io,math
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
rng=random.Random(489);modes=['contain','cover','fill','none','scale-down']
cs=[[rng.randint(80,240),rng.randint(60,220),mode,rng.randint(0,100),rng.randint(0,100)]for mode in modes for i in range(8)]
cs += [[80,220,'cover',100,0],[240,60,'cover',0,100],[80,60,'none',100,100],[240,220,'scale-down',7,93]]
pal=np.array([[229,90,68],[236,183,75],[86,165,122],[72,121,184],[229,232,240]])
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in [1440,320]:
  page=b.new_page(viewport={'width':width,'height':844},offline=True,device_scale_factor=1);page.goto(Path('index.html').resolve().as_uri());page.locator('#out').wait_for(state='visible')
  count=0
  for W,H,mode,x,y in cs:
   a=[W,H,mode,x,y];z=page.evaluate("""a=>{['width','height','mode','x','y'].forEach((k,i)=>document.getElementById(k).value=a[i]);document.getElementById('width').dispatchEvent(new Event('input'));let el=document.getElementById('probe'),r=el.getBoundingClientRect(),c=getComputedStyle(el);return [r.width,r.height,c.objectFit,c.objectPosition,document.documentElement.scrollWidth]}""",a)
   assert z[:4]==[W,H,mode,f'{x}% {y}%'] and z[4]<=width
   A,B=W/160,H/100
   if mode=='fill':cw,ch=W,H
   elif mode=='none':cw,ch=160,100
   else:
    s=max(A,B)if mode=='cover'else min(A,B,1)if mode=='scale-down'else min(A,B);cw,ch=160*s,100*s
   ox,oy=(W-cw)*x/100,(H-ch)*y/100
   px=np.array(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'))
   assert abs(px.shape[0]-H)<=1 and abs(px.shape[1]-W)<=1
   Y,X=np.meshgrid(np.arange(px.shape[0])+.5,np.arange(px.shape[1])+.5,indexing='ij')
   # Inverse content mapping, skip only anti-aliased pixels near source edges and midlines.
   inside=(X>ox)&(X<ox+cw)&(Y>oy)&(Y<oy+ch)
   ids=np.where(inside,((Y>oy+ch/2).astype(int)*2+(X>ox+cw/2).astype(int)),4)
   safe=np.ones(px.shape[:2],dtype=bool)
   for v in [ox,ox+cw/2,ox+cw]:safe &= abs(X-v)>3
   for v in [oy,oy+ch/2,oy+ch]:safe &= abs(Y-v)>3
   safe &= (X>3)&(X<W-3)&(Y>3)&(Y<H-3)
   bad=safe&np.any(px!=pal[ids],axis=2)
   if bad.any():
    coords=np.argwhere(bad);print('mismatch direct pixels',a,'viewport',width,'bbox',coords.min(axis=0).tolist(),coords.max(axis=0).tolist(),'actual first',px[bad][:5].tolist(),'expected first',pal[ids[bad]][:5].tolist(),flush=True)
   assert not bad.any(),(a,int(bad.sum()))
   count+=int(safe.sum())
  print(width,'PASS 44 additional actual native element screenshots,',count,'independent inverse-mapped interior pixel colors (including background), all fit modes/offsets')
  page.close()
 b.close()
