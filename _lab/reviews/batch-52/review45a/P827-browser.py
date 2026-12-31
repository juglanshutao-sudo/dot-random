import sys,os,itertools,io,runpy
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);predict=runpy.run_path(str(Path(__file__).with_name('P827-independent.py')),run_name='review')['predict']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1);page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate('document.fonts.ready')
  cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  observed={}
  for mode,size,s in itertools.product(['normal','sub','super'],['40','48'],['1234','1111']):
   page.locator('#variant').select_option(mode);page.locator('#size').select_option(size);page.locator('#sample').select_option(s);a=page.evaluate('window.last')
   assert a['supported'] and a['loaded'] and a['variant']==mode and a['size']==size+'px' and a['text']==s
   f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==4
   g,E,Y=predict(s,mode,int(size),a['baseline']);assert abs(E-a['width'])<2.1
   im=np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));mask=np.max(im,axis=2)<90;ys,xs=np.nonzero(mask);assert abs(min(ys)-Y[0])<4 and abs(max(ys)+1-Y[1])<4
   observed[mode,size,s]=(a['width'],min(ys),max(ys))
   print(w,mode,size,s,g,'advance',a['width'],'bboxY',min(ys),max(ys))
  for size,s in itertools.product(['40','48'],['1234','1111']):
   n,a,c=[observed[k,size,s] for k in ['normal','sub','super']];assert a[0]<n[0] and c[0]<n[0] and a[1]>c[1]
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
