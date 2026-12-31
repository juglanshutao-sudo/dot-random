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
  cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  pixels={}
  for skip,sample,off in itertools.product(['auto','none'],['gypq','HIME'],['1','3']):
   page.locator('#skip').select_option(skip);page.locator('#sample').select_option(sample);page.locator('#off').select_option(off)
   a=page.evaluate('window.last');assert a['skip']==skip and a['text']==sample and a['offset']==off+'px' and a['loaded']
   fonts=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(fonts)==1 and fonts[0]['isCustomFont'] and fonts[0]['glyphCount']==4
   im=np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'),dtype=np.int16);R,G,B=np.moveaxis(im,2,0)
   # Independent red chroma margin, not exact author threshold
   red=(R>125)&(R-G>90)&(R-B>90)
   assert red.sum()>0;pixels[skip,sample,off]=red
   print(w,skip,sample,off,'red chroma pixels',int(red.sum()))
  for off in ['1','3']:
   assert pixels['auto','gypq',off].sum()<pixels['none','gypq',off].sum()
   assert np.array_equal(pixels['auto','HIME',off],pixels['none','HIME',off])
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
