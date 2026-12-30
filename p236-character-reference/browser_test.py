from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert q.locator('#output').inner_text()=='<中文> & © 😀' and '完全一致' in q.locator('#check').inner_text()
 q.locator('#numeric').click();assert '完全一致' in q.locator('#check').inner_text() and 'C1 映射' in q.locator('#warnings').inner_text()
 q.locator('#escape').click();assert '&lt;b&gt;' in q.locator('#output').inner_text() and '完全一致' in q.locator('#check').inner_text()
 q.locator('#mode').select_option('decode');q.locator('#source').fill('&lt;img src=x&gt;');q.locator('#run').click();assert q.locator('#output').inner_text()=='<img src=x>' and q.locator('img').count()==0
 q.locator('#source').fill('&copy');q.locator('#run').click();assert q.locator('#result').is_hidden()
 q.locator('#normal').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#source').fill('A'*10000);q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#output').evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#numeric').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS named/numeric replacement/C1, encode, no HTML insertion, strict, long input dual width, offline');b.close()
