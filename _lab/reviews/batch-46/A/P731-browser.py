import sys,itertools,os,io,json,hashlib
from pathlib import Path
from PIL import Image,ImageChops
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in [1440,320]:
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1)
  page=ctx.new_page();errors=[];net=[]
  page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());page.evaluate('document.fonts.ready')
  cdp=ctx.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable');root=cdp.send('DOM.getDocument')['root']['nodeId'];nid=cdp.send('DOM.querySelector',{'nodeId':root,'selector':'#glyph'})['nodeId']
  pixels={};families=set()
  for syn,weight,style in itertools.product(['none','weight','style','weight style'],['400','700'],['normal','italic']):
   page.locator('#syn').select_option(syn);page.locator('#weight').select_option(weight);page.locator('#style').select_option(style)
   d=page.evaluate('window.last');assert d['weight']==weight and d['style']==style and d['loaded'] and len(d['faces'])==1
   f=cdp.send('CSS.getPlatformFontsForNode',{'nodeId':nid})['fonts'];assert len(f)==1 and f[0]['isCustomFont'] and f[0]['glyphCount']==4
   families.add(f[0]['familyName'])
   png=page.locator('#probe').screenshot();im=Image.open(io.BytesIO(png)).convert('L');assert im.width in (232,233) and im.height in (90,91);pixels[syn,weight,style]=im
  assert len(families)==1 and 'DejaVu' in next(iter(families))
  baseline=pixels['none','400','normal']
  for k,im in pixels.items():
   syn,wgt,sty=k
   changed=(wgt=='700' and 'weight' in syn) or (sty=='italic' and 'style' in syn)
   diff=ImageChops.difference(im,baseline);count=sum(1 for x in diff.getdata() if x)
   assert (count>0)==changed,(k,count)
   print(w,k,count,'changed luminance pixels',families)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
