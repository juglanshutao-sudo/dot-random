from pathlib import Path
from playwright.sync_api import sync_playwright
import os
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':950},offline=True);errors=[];req=[]
 q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((root/'index.html').as_uri())
 assert '首选 zh-Hans-CN' in q.locator('#top').inner_text() and 'en-US · q=0排除' in q.locator('#rows').inner_text()
 q.locator('#header').fill('en;q=0.8, *;q=0');q.locator('#run').click();assert '首选 en-US' in q.locator('#top').inner_text() and 'ja · q=0排除' in q.locator('#rows').inner_text()
 q.locator('#header').fill('en;q=0.1234');q.locator('#run').click();assert 'q语法' in q.locator('#error').inner_text()
 q.locator('#empty').click();assert '5 个合格' in q.locator('#top').inner_text()
 q.locator('#sample').click();q.screenshot(path=str(root/'evidence/desktop.png'),full_page=True)
 long='en'+'-abcdefg'*31
 for w in [1440,320]:
  q.set_viewport_size({'width':w,'height':844});q.locator('#offers').fill(long);q.locator('#header').fill('en');q.locator('#run').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and q.locator('#rows .row').first.evaluate('e=>e.scrollWidth<=e.clientWidth')
 q.locator('#sample').click();q.screenshot(path=str(root/'evidence/mobile.png'),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('PASS specific q=0 over generic, wildcard, absent, strict q, 250char tag dual widths, offline');b.close()
