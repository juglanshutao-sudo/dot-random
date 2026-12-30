import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':970},accept_downloads=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k in ['ramp','wave','sharp','spot','high','stripe']:
   for n in [5,9,17]:
    q.select_option('#field',k);q.select_option('#n',str(n));assert q.locator('canvas').count()==4 and q.locator('#rows tr').count()==2
    assert q.locator('canvas').first.evaluate('(e)=>e.width')==n and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.select_option('#field','ramp');q.select_option('#n','5');assert '0.000000' in q.locator('#rows tr').first.inner_text()
  with q.expect_download() as got:q.click('#csv')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes()
  q.select_option('#field','sharp');q.select_option('#n','9');assert not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'18 configs, canvas source dimensions, ramp exact, csv, no overflow/errors')
 b.close()
