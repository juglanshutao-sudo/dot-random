import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto(Path('index.html').resolve().as_uri())
  tags=['en'+'-abcdefg'*30+'-'+str(i).zfill(3) for i in range(38)]
  q.locator('#header').fill(','.join(tags));q.locator('#offers').fill('\n'.join(tags));q.locator('#run').click()
  assert '38 个合格' in q.locator('#top').inner_text() and q.locator('#rows .row').count()==38
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  for k in ['top','rows','ranges']:assert q.locator('#'+k).evaluate('e=>e.scrollWidth<=e.clientWidth+1')
  q.close()
 b.close()
print('PASS 38 near max255 language tags/ranges, both text boxes near10k, local and document widths')
