import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':970},accept_downloads=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i in range(20):
   q.select_option('#case',str(i));q.select_option('#n',str([16,32,64,128][i%4]));assert q.locator('#rows tr').count()==4 and q.locator('canvas').count()==1;assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.select_option('#case','2');q.select_option('#n','16');assert '0.000000' in q.locator('#grid article').first.inner_text() and '0.000000' not in q.locator('#grid article').nth(1).locator('.metric span').first.inner_text()
  with q.expect_download() as got:q.click('#csv')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes()
  q.select_option('#case','7');q.select_option('#n','32');assert not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'20 selections, contact counterexample, CSV exact, no overflow/errors')
 b.close()
