from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':900});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '吻合' in q.locator('#finfo').inner_text()
 fixed=q.locator('#fixed table').evaluate('(x)=>x.getBoundingClientRect().width');auto=q.locator('#auto table').evaluate('(x)=>x.getBoundingClientRect().width');assert auto>fixed
 for w,c,n,mode in [(180,40,1,'word'),(401,100,160,'word'),(900,800,160,'spaces'),(360,100,20,'spaces')]:
  for i,v in zip(['w','c','n'],[w,c,n]):q.locator('#'+i).fill(str(v))
  q.locator('#mode').select_option(mode);q.locator('#run').click();assert '吻合' in q.locator('#finfo').inner_text()
  q.locator('#ell').check();q.locator('#run').click();assert '吻合' in q.locator('#finfo').inner_text();q.locator('#ell').uncheck()
 q.locator('#mode').select_option('word');q.locator('#n').fill('160');q.locator('#run').click()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':900});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 q.locator('#w').fill('');q.locator('#run').click();assert q.locator('#results').is_hidden()
 assert not err and all(x.startswith('file:') for x in req);print('PASS actual fixed width formula, auto long token expands, mode/ellipsis/extremes, offline dual widths');b.close()
