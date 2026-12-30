import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':920});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for name in ['90,0,0,0,0,90','32,20,33,21,32,22','-20,-60,35,60,55,-120','30.367629,80.165146,41.722113,41.998463,-45.625298,153.325598']:
   q.click(f'[data-preset="{name}"]');assert q.locator('#figure svg').count()==1 and q.locator('#result tbody tr').count()==3
   assert q.locator('svg path,svg text,svg circle,svg polygon').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-.001&&b.y>=v.y-.001&&b.x+b.width<=v.x+v.width+.001&&b.y+b.height<=v.y+v.height+.001})') and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for k,v in zip(['a1','a2','b1','b2','c1','c2'],[0,0,0,90,0,-90]):q.fill('#'+k,str(v))
  assert not q.locator('#figure svg').count();q.click('#run');assert '退化' in q.locator('#status').inner_text() and not q.locator('#result').inner_text()
  q.click('[data-preset="90,0,0,0,0,90"]');assert '1.570796' in q.locator('#result').inner_text();q.fill('#radius','1000');q.click('#run');assert q.locator('#figure svg').count()==1 and not err
  q.fill('#radius','1');q.click('#run');q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'4 presets, degenerate reject, radius scale, stale, svg bbox and no overflow/errors')
 b.close()
