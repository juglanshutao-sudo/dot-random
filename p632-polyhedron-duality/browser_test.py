from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for t,v,f,n in [('cube',8,6,12),('octa',6,8,12),('tetra',4,4,6)]:
   q.locator('#type').select_option(t);assert q.locator('#p line').count()==n and q.locator('#q line').count()==n
   for mode,num in [('face',f),('vertex',v)]:
    q.locator('#mode').select_option(mode);assert q.locator('#item option').count()==num;q.locator('#item').select_option(str(num-1));assert q.locator('#p polygon').count()+q.locator('#q polygon').count()==1
   before=q.locator('#p').inner_html();q.locator('#yaw').fill('135');q.locator('#pitch').fill('-35');assert q.locator('#p').inner_html()!=before;q.locator('#reset').click()
  q.locator('#type').select_option('cube');q.locator('#mode').select_option('face');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'3 solids/face vertex mapping/actual rotation/reset/no overflow');q.close()
 b.close()
