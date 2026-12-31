import sys,os,itertools,io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w,pref in itertools.product([1440,320],['light','dark']):
  ctx=b.new_context(viewport={'width':w,'height':900},offline=True,color_scheme=pref,device_scale_factor=1)
  page=ctx.new_page();errors=[];requests=[]
  page.on('pageerror',lambda x:errors.append(str(x)));page.on('request',lambda x:requests.append(x.url) if x.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri()); colors={}
  for scheme,d in itertools.product(['light','dark','light dark','normal'],['0','1']):
   page.locator('#scheme').select_option(scheme);page.locator('#disabled').select_option(d)
   state=page.evaluate("window.last");assert state['preference']==pref and state['declared']==scheme and state['disabled']==d
   assert page.locator('#field').is_disabled()==(d=='1')
   probe=Image.open(io.BytesIO(page.locator('#swatch').screenshot())).convert('RGB');pixel=probe.getpixel((50,16))
   text=state['styles']['swatch']['background'];rgb=tuple(map(int,text[4:-1].split(',')));assert pixel==rgb
   colors[scheme,d]=pixel
   field=Image.open(io.BytesIO(page.locator('#field').screenshot())).convert('RGB')
   print(w,pref,scheme,d,'canvas=',pixel,'field center=',field.getpixel((50,16)))
  for d in ['0','1']:
   assert colors['light',d]!=colors['dark',d]
   assert colors['light dark',d]==colors[pref,d]
   assert colors['normal',d]==colors['light',d]
  page.locator('#scheme').select_option('light dark');page.emulate_media(color_scheme='dark' if pref=='light' else 'light')
  page.wait_for_function("(p)=>window.last.preference===p",arg='dark' if pref=='light' else 'light')
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and not requests
  ctx.close()
 b.close()
