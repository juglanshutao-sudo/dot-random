from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900},accept_downloads=True);errors=[];q.on('pageerror',lambda e:errors.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['8','16','32']:
   q.select_option('#n',n)
   for k in ['0','1','2','3']:
    q.select_option('#kind',k);q.locator('#k').fill(str(int(n)**2));assert '∞' in q.locator('#dm').inner_text();assert '∞' in q.locator('#hm').inner_text();q.locator('#k').fill('4');assert q.locator('#budget').inner_text()==f'4/{int(n)**2}'
  with q.expect_download() as d:q.click('#export')
  assert d.value.suggested_filename=='transform.csv'
  q.select_option('#n','16');q.select_option('#kind','2');q.locator('#k').fill('16');assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print(w,'12 modes full/partial and CSV');q.close()
 b.close()
