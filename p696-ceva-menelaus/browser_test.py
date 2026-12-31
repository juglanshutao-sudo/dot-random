from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for title,expected in [('内部共点','三线共点'),('三线平行','无有限共点'),('外部共点','三线共点'),('三点共线','三点共线'),('普通情况','既不')]:
   q.get_by_role('button',name=title,exact=True).click();assert expected in q.locator('#status').inner_text()
  q.locator('#r').fill('-1');assert '退化' in q.locator('#status').inner_text() and q.locator('#plot circle').count()==0;q.locator('#r').fill('1');q.locator('#s').fill('2');q.click('#men');assert '三点共线' in q.locator('#status').inner_text();q.click('#ceva');assert '三线共点' in q.locator('#status').inner_text();q.get_by_role('button',name='三点共线',exact=True).click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'5 presets, degenerate, auto solve');q.close()
 b.close()
