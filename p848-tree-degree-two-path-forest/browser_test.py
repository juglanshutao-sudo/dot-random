import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(Path('index.html').resolve().as_uri())
  assert page.locator('#table tbody tr').count()>0
  page.locator('#p').fill('0 1');page.locator('#w').fill('5 5');page.locator('#go').click();assert '最大总边权 10；选 2 条边' in page.locator('#result').inner_text()
  page.locator('#p').fill('0 0 0');page.locator('#w').fill('5 4 3');page.locator('#go').click();assert '最大总边权 9；选 2 条边' in page.locator('#result').inner_text()
  page.locator('#w').fill('-1 -2 -3');page.locator('#go').click();assert '最大总边权 0；选 0 条边' in page.locator('#result').inner_text()
  page.locator('#w').fill('1');page.locator('#go').click();assert page.locator('#err').inner_text()

  page.reload();assert not errors and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path='evidence/'+name+'.png',full_page=True);page.close();print(name,'PASS',flush=True)
 b.close()
