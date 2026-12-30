import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':940});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  q.click('#h');q.click('[data-rc="1,1"]');assert q.locator('.wall').count()==1 and '浅绿墙 3' in q.locator('#counts').inner_text();q.click('#v');q.click('[data-rc="1,1"]');assert q.locator('.wall').count()==1 and '不合法' in q.locator('#status').inner_text();q.click('#undo');assert q.locator('.wall').count()==0
  for i in [17,7,12,17,7,16,2]:
   assert q.locator(f'[data-i="{i}"]').evaluate('(e)=>e.classList.contains("legal")'),i;q.click(f'[data-i="{i}"]')
  assert '浅绿获胜' in q.locator('#status').inner_text();q.click('#undo');assert '获胜' not in q.locator('#status').inner_text()
  q.click('#reset');q.click('#h');q.click('[data-rc="1,1"]');q.click('#v')
  assert q.locator('.anchor').evaluate_all('(es)=>es.every(e=>e.getBoundingClientRect().width>=24&&e.getBoundingClientRect().height>=24)') and not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'wall placement/invalid crossing/undo; 7-ply full jump and win; 24px anchors/no overflow/errors')
 b.close()
