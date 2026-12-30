import os
import itertools
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':width,'height':844});err=[];external=[]
  q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:external.append(r.url) if not r.url.startswith(('file:','about:')) else None)
  q.goto(Path('index.html').resolve().as_uri())
  for a,c,d in itertools.product([None,-999,0,999],[-999,-3,0,2,999],[-999,-3,0,2,999]):
   q.locator('#mode').select_option('auto' if a is None else 'context')
   if a is not None:q.locator('#a').fill(str(a))
   q.locator('#c').fill(str(c));q.locator('#b').fill(str(d));q.locator('#run').click()
   expect='C' if (c if a is None else a)>d else 'B'
   assert f'模型 {expect} / 浏览器 {expect}' in q.locator('#order').inner_text(),(a,c,d,q.locator('#order').inner_text())
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and not external
  q.close()
 print('PASS 100 independently generated CSS stacking cases on each actual offline width incl negative / tie / ±999, no errors / overflow')
 b.close()
