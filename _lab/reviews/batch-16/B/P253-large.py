from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)))
  q.goto(Path('index.html').resolve().as_uri())
  q.locator('#data').fill(','.join(['1000000','0']*64));q.locator('#k').fill('20000');q.locator('#seed').fill('4294967295');q.locator('#run').click()
  assert q.locator('#table tr').count()==129 and q.locator('#alias tr').count()==129
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.close()
 b.close()
print('PASS 128 maximum weights and 20000 samples, max seed, both widths')
