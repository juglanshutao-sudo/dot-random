from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
 for mode,a,c,d,expected in [('context',1,999,2,'B'),('auto',0,999,2,'C'),('context',2,999,2,'B'),('context',-2,-9,-3,'C'),('auto',0,-2,-3,'C'),('context',0,0,0,'B')]:
  q.locator('#mode').select_option(mode)
  if mode=='context':q.locator('#a').fill(str(a))
  q.locator('#c').fill(str(c));q.locator('#b').fill(str(d));q.locator('#run').click()
  assert f'模型 {expected} / 浏览器 {expected}' in q.locator('#order').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});q.locator('#run').click();assert '吻合' in q.locator('#order').inner_text();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
 q.locator('#c').fill('');assert q.locator('#result').is_hidden();q.locator('#run').click();assert q.locator('#result').is_hidden()
 assert not err and all(x.startswith(('file:','about:')) for x in req);print('PASS native stacking 6 cases, nested vs auto, negative/tie, stale/invalid, offline dual widths');b.close()
