import sys,itertools,os,io
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1)
  page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate('document.fonts.ready')
  cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId']
  nodes=[cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#'+k})['nodeId'] for k in ['ones','eights','mixed']]
  widths={}
  for v,size in itertools.product(['normal','proportional-nums','tabular-nums'],['32','40']):
   page.locator('#num').select_option(v);page.locator('#size').select_option(size)
   a=page.evaluate('window.last');assert a['variant']==v and a['size']==size+'px' and a['loaded']
   for nid in nodes:
    f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==4
   im=np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'),dtype=np.int16);R,G,B=np.moveaxis(im,2,0);red=(R>125)&(R-G>90)&(R-B>90);cols=np.where(red.any(axis=0))[0]
   widths[v,size]=list(a['widths'].values());print(w,v,size,widths[v,size],'red columns',cols.tolist())
   if v=='tabular-nums':assert len(set(widths[v,size]))==1 and len(cols)<=2
   else:assert widths[v,size][1]-widths[v,size][0]>4 and len(cols)>2
  for s in ['32','40']:assert widths['normal',s]==widths['proportional-nums',s]
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
