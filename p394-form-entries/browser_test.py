from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json
p=Path(__file__).parent
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(offline=True,viewport={'width':1440,'height':920});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
 assert '吻合' in q.locator('#check').inner_text()
 q.locator('#disable').check();q.locator('#blue').check();q.locator('#slow').check();q.locator('#tags').select_option(['a','b']);assert q.locator('#results').is_hidden()
 q.locator('#submitB').click();r=json.loads(q.locator('#entries').inner_text());assert ['action','save'] in r and ['title','中文 demo +'] not in r and ['color','red'] in r and ['color','blue']in r and ['tag','a']in r and ['tag','b']in r;assert '吻合' in q.locator('#check').inner_text()
 q.locator('#run').click();assert ['action','save'] not in json.loads(q.locator('#entries').inner_text())
 q.locator('#disable').uncheck();q.locator('#title').fill('a+'+'中'*200);q.locator('#run').click();assert '吻合' in q.locator('#check').inner_text()
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':920});assert q.evaluate('document.documentElement.scrollWidth<=innerWidth');q.screenshot(path=str(p/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True,timeout=120000)
 assert not err and all(x.startswith('file:') for x in req) and q.url.endswith('/index.html');print('PASS actual FormData submitter, disabled, repeated names, multiple select, UTF8 URL encoding, stale, no submission offline dual widths');b.close()
