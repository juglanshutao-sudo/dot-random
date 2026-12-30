import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':960},accept_downloads=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i in range(8):
   q.select_option('#case',str(i))
   for n in [0,6]:
    q.select_option('#iter',str(n));assert q.locator('#rows tr').count()==7 and q.locator('svg polygon').count()==3
    assert q.locator('svg polygon,svg circle').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=400&&b.y+b.height<=400})') and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  with q.expect_download() as got:q.click('#csv')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes()
  q.select_option('#case','4');q.select_option('#iter','3');assert not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'8 shapes × extremes, SVG bounds, CSV exact and no overflow/errors')
 b.close()
