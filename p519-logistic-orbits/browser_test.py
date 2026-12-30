import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':960},accept_downloads=True);err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for r,period in [('2.8',1),('3.5',4),('3.83',3),('3.9',None)]:
   q.click(f'[data-r="{r}"]');assert q.locator('#grid svg').count()==2
   if period:assert '周期候选 '+str(period) in q.locator('#metrics').inner_text()
   assert q.locator('svg text,svg path,svg circle').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-.001&&b.y>=v.y-.001&&b.x+b.width<=v.x+v.width+.001&&b.y+b.height<=v.y+v.height+.001})') and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.fill('#r','4');q.fill('#x','.5');q.click('#run');assert '周期候选 1' in q.locator('#metrics').inner_text()
  q.fill('#r','4.1');assert not q.locator('#grid svg').count();q.click('#run');assert '2.5' in q.locator('#status').inner_text()
  q.fill('#r','3.9');q.fill('#x','.123');q.click('#run')
  with q.expect_download() as got:q.click('#csv')
  assert Path(got.value.path()).read_bytes()==Path('evidence/metrics.csv').read_bytes() and not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'four presets, r4 special seed, invalid/stale/CSV/SVG bbox and no overflow/errors')
 b.close()
