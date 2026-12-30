import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':960},accept_downloads=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k,seed,n in [(4,0,0),(32,4294967295,12),(16,31,8)]:
   for a,v in [('count',k),('seed',seed),('steps',n)]:q.fill('#'+a,str(v))
   assert q.locator('#grid canvas').count()==0;q.click('#run');assert q.locator('#rows tr').count()==n+1 and q.locator('#grid canvas').count()==2
   images=q.locator('canvas').evaluate_all('(els)=>els.map(e=>e.toDataURL())');q.click('#run');assert q.locator('canvas').evaluate_all('(els)=>els.map(e=>e.toDataURL())')==images
  q.fill('#count','3');q.click('#run');assert q.locator('canvas').count()==0;q.fill('#count','16');q.click('#run')
  with q.expect_download() as got:q.click('#csv')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes()
  assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'three configs, bit deterministic canvas, stale clear, invalid, csv bytes, no overflow')
 b.close()
