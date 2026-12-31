import sys,itertools,os,io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def rgb(s):return tuple(map(int,s[4:-1].split(',')))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,pref,mode in itertools.product([1440,320],['light','dark'],['none','active']):
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1,color_scheme=pref,forced_colors=mode)
  page=ctx.new_page();errors=[];net=[];page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:net.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for a,k in itertools.product(['auto','none'],['0','1']):
   page.locator('#adjust').select_option(a);page.locator('#pal').select_option(k)
   d=page.evaluate('window.last');assert d['active']==(mode=='active') and d['adjust']==a and d['palette']==int(k)
   im=Image.open(io.BytesIO(page.locator('#swatch').screenshot())).convert('RGB');pixel=im.getpixel((10,10));border=im.getpixel((1,1))
   sty=d['styles']['swatch'];assert pixel==rgb(sty['background']) and border==rgb(sty['border'])
   expected=[(230,60,65),(142,72,199)][int(k)]
   if mode=='active' and a=='auto':assert pixel!=expected
   else:assert pixel==expected
   btn=Image.open(io.BytesIO(page.locator('#btn').screenshot())).convert('RGB');field=Image.open(io.BytesIO(page.locator('#field').screenshot())).convert('RGB')
   print(w,pref,mode,a,k,'pixels (swatch bg,border,button,field)',pixel,border,btn.getpixel((7,7)),field.getpixel((7,7)))
  page.locator('#adjust').select_option('auto');page.emulate_media(forced_colors='none' if mode=='active' else 'active')
  page.wait_for_function("(v)=>window.last.active===v",arg=mode=='none')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not net
  ctx.close()
 b.close()
