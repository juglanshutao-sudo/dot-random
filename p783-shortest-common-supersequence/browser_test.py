import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(Path('index.html').resolve().as_uri())
  assert page.locator('#table tbody tr').count()>0
  assert '最短长度 5' in page.locator('#result').inner_text()
  page.locator('#a').fill('a');page.locator('#b').fill('b');page.locator('#go').click();assert 'SCS "ab"' in page.locator('#result').inner_text()
  page.locator('#a').fill('😀甲');page.locator('#b').fill('甲😀');page.locator('#go').click();assert '最短长度 3' in page.locator('#result').inner_text()
  page.locator('#a').fill('');page.locator('#b').fill('');page.locator('#go').click();assert '最短长度 0' in page.locator('#result').inner_text()

  page.reload();assert not errors and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path='evidence/'+name+'.png',full_page=True);page.close();print(name,'PASS',flush=True)
 b.close()
