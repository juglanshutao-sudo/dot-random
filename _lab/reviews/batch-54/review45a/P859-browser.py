import sys,os,itertools,io,runpy
from pathlib import Path
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);predict=runpy.run_path(str(Path(__file__).with_name('P859-independent.py')),run_name='review')['predict']
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1);page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate('document.fonts.ready')
  cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  def mask():return np.max(np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB')),axis=2)<90
  obs={}
  for mode,size,s in itertools.product(['normal','styleset(alt-a)'],['40','48'],['a','aaaa','HHHH']):
   page.locator('#variant').select_option(mode);page.locator('#size').select_option(size);page.locator('#sample').select_option(s);a=page.evaluate('window.last');alt=mode!='normal'
   assert a['supported'] and a['loaded'] and a['variant']==mode and a['size']==size+'px' and a['text']==s
   f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==len(s)
   g,E,R,M,B=predict(s,int(size),alt);assert abs(E-a['width'])<=len(s)*.5+.1
   im=mask();ys,xs=np.nonzero(im);assert abs((max(xs)-min(xs)+1)-(B[2]-B[0]))<=len(s)*.5+3 and abs((max(ys)-min(ys)+1)-(B[3]-B[1]))<=3
   page.locator('#glyph').evaluate('(g,x)=>{g.style.fontVariantAlternates="normal";g.style.fontFeatureSettings=\'"ss01" \'+x}',1 if alt else 0);assert np.array_equal(im,mask());page.locator('#glyph').evaluate('(g)=>{g.style.fontFeatureSettings="normal"}')
   obs[mode,size,s]=(a['width'],im)
   print(w,mode,size,s,g,a['width'])
  for size,s in itertools.product(['40','48'],['a','aaaa','HHHH']):
   x,y=[obs[k,size,s] for k in ['normal','styleset(alt-a)']]
   if s=='HHHH':assert x[0]==y[0] and np.array_equal(x[1],y[1])
   else:assert x[0]<y[0] and not np.array_equal(x[1],y[1])
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
