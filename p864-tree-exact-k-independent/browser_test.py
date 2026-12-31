import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for name,w,h in [('desktop',1440,900),('mobile',320,780)]:
  page=b.new_page(viewport={'width':w,'height':h},offline=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(Path('index.html').resolve().as_uri())
  assert page.locator('#table tbody tr').count()>0
  page.fill('#w','-5 -2');page.fill('#p','0');page.fill('#k','1');page.click('#go');assert page.locator('#result').inner_text()=='最大权 -2；恰选 1'
  page.fill('#k','2');page.click('#go');assert page.locator('#result').inner_text()=='不可行：恰选 2'
  page.fill('#p','1');assert page.locator('#table tbody tr').count()==0;page.click('#go');assert page.locator('#err').inner_text()

  page.reload();assert not errors and page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path='evidence/'+name+'.png',full_page=True);page.close();print(name,'PASS',flush=True)
 b.close()
