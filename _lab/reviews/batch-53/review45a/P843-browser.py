import sys,os,itertools,io,runpy
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);predict=runpy.run_path(str(Path(__file__).with_name('P843-independent.py')),run_name='review')['predict']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1);page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate('document.fonts.ready')
  cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  def mask():return np.max(np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')),axis=2)<90
  values={}
  for stretch,size,s in itertools.product(['75','87.5','100'],['32','40'],['HHHH','WIWI']):
   page.locator('#stretch').select_option(stretch);page.locator('#size').select_option(size);page.locator('#sample').select_option(s);a=page.evaluate('window.last')
   assert a['loaded'] and a['stretch']==stretch+'%' and a['size']==size+'px' and a['text']==s and a['transform']=='none' and a['weight']=='400'
   f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==4
   expected,_=predict(float(stretch),int(size),s);assert abs(expected-a['width'])<2.1
   im=mask();page.locator('#glyph').evaluate('(g,x)=>{g.style.fontStretch="100%";g.style.fontVariationSettings=\'"wdth" \'+x}',stretch);ref=mask()
   assert np.array_equal(im,ref)
   page.locator('#glyph').evaluate('(g)=>{g.style.fontVariationSettings="normal"}')
   values[stretch,size,s]=(a['width'],im)
   print(w,stretch,size,s,a['width'],int(im.sum()))
  for size,s in itertools.product(['32','40'],['HHHH','WIWI']):
   a,b1,c=[values[k,size,s] for k in ['75','87.5','100']];assert a[0]<b1[0]<c[0] and not np.array_equal(a[1],b1[1]) and not np.array_equal(b1[1],c[1])
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
