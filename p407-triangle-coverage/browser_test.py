import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  page=b.new_page(viewport={'width':w,'height':1000},accept_downloads=True);err=[];page.on('pageerror',lambda e:err.append(str(e)));page.route('http**/*',lambda r:r.abort());page.goto(Path('index.html').resolve().as_uri())
  for i in range(12):
   page.select_option('#case',str(i))
   for n in (1,2,4,8):
    page.select_option('#n',str(n));assert page.locator('#truth rect').count()==256;assert f'样点数 {256*n*n}' in page.locator('#info').inner_text();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  with page.expect_download() as got:page.click('#save')
  assert Path(got.value.path()).read_text()==Path('evidence/metrics.csv').read_text().rstrip('\n')
  assert not err,err
  page.select_option('#case','2');page.select_option('#n','4');page.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);page.close();print(w,'48 selections, CSV equality, no overflow/errors')
 b.close()
