import sys,os,itertools,io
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
  observed={}
  for lig,size,text in itertools.product(['common-ligatures','none'],['40','48'],['fifi','flfl','abcd']):
   page.locator('#lig').select_option(lig);page.locator('#size').select_option(size);page.locator('#sample').select_option(text);a=page.evaluate('window.last')
   assert a['ligatures']==lig and a['size']==size+'px' and a['text']==text and a['loaded'] and a['kerning']=='none'
   f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==(2 if lig=='common-ligatures' and text!='abcd' else 4)
   im=np.asarray(Image.open(io.BytesIO(page.locator('#probe').screenshot())).convert('RGB'));black=np.max(im,axis=-1)<120;observed[lig,size,text]=(a['width'],black)
   print(w,lig,size,text,'glyph count',f[0]['glyphCount'],'advance',a['width'],'dark mask',np.sum(black))
  for size,text in itertools.product(['40','48'],['fifi','flfl','abcd']):
   u,P=observed['common-ligatures',size,text];v,Q=observed['none',size,text]
   if text=='abcd':assert u==v and np.array_equal(P,Q)
   else:assert not np.array_equal(P,Q)
   if text=='fifi' and size=='48':assert abs(u-v)>.01
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
