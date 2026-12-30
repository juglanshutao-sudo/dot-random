import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)))
  q.goto(Path('index.html').resolve().as_uri())
  q.locator('#data').fill(','.join(str(-1000000 if i%2 else 1000000) for i in range(512)));q.locator('#run').click()
  assert q.locator('#merge .chip').count()==q.locator('#quick .chip').count()==512
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close()
 b.close()
print('PASS 512 legal long number records both widths')
