from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for opt in ['parallel','infinity','duplicate','generic']:
   q.select_option('#preset',opt)
   if opt=='duplicate':assert '重复' in q.locator('#status').inner_text();assert q.locator('#table tr').count()==0;continue
   assert q.locator('#table tr').count()==3 and '残差' in q.locator('#metrics').inner_text()
   if opt=='parallel':assert q.locator('#table').inner_text().count('∞')==1
   if opt=='infinity':assert q.locator('#table').inner_text().count('∞')==3
  q.fill('#a','0');assert '半轴' in q.locator('#status').inner_text();q.fill('#a','2');q.fill('#F','300');assert q.locator('#table tr').count()==3
  q.select_option('#preset','generic');assert q.locator('#diagram line[stroke="#21896e"]').count()==1 and '(图外)' not in q.locator('#table').inner_text()
  q.select_option('#preset','parallel');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'generic/one/full infinity, duplicate and axis guard');q.close()
 b.close()
