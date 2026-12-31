import sys,os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
import io
def run(p,exercise):
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=os.getenv('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox','--disable-dev-shm-usage'])
  for w in (1440,320):
   ctx=browser.new_context(viewport={'width':w,'height':900},offline=True,device_scale_factor=1)
   page=ctx.new_page(); errors=[]; http=[]
   page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:http.append(r.url) if r.url.startswith(('http:','https:')) else None)
   page.goto((p/'index.html').resolve().as_uri()); exercise(page,p)
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),w
   assert not errors and not http,(errors,http)
   print('offline',w,'browser OK')
   ctx.close()
  browser.close()
