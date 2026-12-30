from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto(Path('index.html').resolve().as_uri())
  q.locator('#width').fill('80');q.locator('#source').fill(' '.join(['A'*80]*200));q.locator('#run').click()
  assert q.locator('#greedy .row').count()==q.locator('#optimal .row').count()==200
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  assert q.locator('#greedy .row,#optimal .row').evaluate_all('a=>a.every(e=>e.scrollWidth<=e.clientWidth+1)')
  q.close()
 b.close()
print('PASS 200 words each80 chars maximum legal every output row both widths')
