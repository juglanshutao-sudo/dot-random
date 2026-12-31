from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for opt in ['general','homothety','parallel','translation','broken','invalid']:
   q.select_option('#preset',opt)
   if opt=='invalid':assert '重合' in q.locator('#status').inner_text();assert q.locator('#table tr').count()==0;continue
   assert q.locator('#table tr').count()==4 and '残差' in q.locator('#metrics').inner_text()
   if opt=='homothety':assert q.locator('#table').inner_text().count('∞')==3
   if opt=='parallel':assert q.locator('#table').inner_text().count('∞')>=1
   if opt=='translation':assert q.locator('#table').inner_text().count('∞')==4
   if opt=='broken':assert '破坏' in q.locator('#status').inner_text()
  q.select_option('#preset','general');q.fill('#a','');assert '有限' in q.locator('#status').inner_text();q.fill('#a','.6');assert q.locator('#diagram polygon').count()==2 and q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  assert q.locator('#diagram circle').count()==10 and q.locator('#diagram').inner_html().count('NaN')==0
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'six presets, infinity, drift and invalid');q.close()
 b.close()
