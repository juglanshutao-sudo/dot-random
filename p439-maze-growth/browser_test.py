import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  assert page.locator('#grid svg').count()==2
  for n,seed in [(2,0),(8,7),(24,4294967295),(12,31)]:
   page.fill('#size',str(n));page.fill('#seed',str(seed));assert page.locator('#grid svg').count()==0;page.click('#go');assert page.locator('#grid svg').count()==2;assert f'连通 {n*n}/{n*n}' in page.locator('#grid').inner_text()
  page.fill('#size','1');page.click('#go');assert page.locator('#grid svg').count()==0
  page.fill('#size','12');page.click('#go')
  with page.expect_download() as got:page.click('#download')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors
  page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);page.close();print(w,'4 pairs, invalid rejection, stale cleared, download equality, offline and no overflow')
 b.close()
