import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for name in ['1,1,0,1','1,1,90,1','6,4,45,1']:
   q.click(f'[data-preset="{name}"]');assert q.locator('#grid svg').count()==2
   for u in [0,100,37]:
    q.locator('#time').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',u);assert f'{u}%' in q.locator('#status').inner_text()
    assert q.locator('svg path,svg text,svg circle,svg rect').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-.001&&b.y>=v.y-.001&&b.x+b.width<=v.x+v.width+.001&&b.y+b.height<=v.y+v.height+.001})')
  q.fill('#fx','0');assert q.locator('#grid svg').count()==0;q.click('#run');assert q.locator('#time').is_disabled()
  q.fill('#fx','12');q.fill('#fy','11');q.fill('#amp','2');q.click('#run');assert q.locator('#grid svg').count()==2 and '12:11' in q.locator('#grid').inner_text()
  assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.click('[data-preset="6,4,45,1"]');q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'3 presets, slider, invalid/empty stale, extreme valid, svg bounds, no overflow/errors')
 b.close()
