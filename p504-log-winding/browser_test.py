import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':920});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for preset,wind in [('0,0,1,2,0',2),('-1.4,0,.8,1,10',0),('.5,.3,1,-2,45',-2)]:
   q.click(f'[data-preset="{preset}"]');assert f'绕数 {wind}' in q.locator('#grid').inner_text()
   for v in [0,1000,370]:
    q.locator('#t').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',v);assert f'{v/10:.1f}%' in q.locator('#status').inner_text()
    assert q.locator('svg path,svg text,svg circle,svg line').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return b.x>=v.x-.001&&b.y>=v.y-.001&&b.x+b.width<=v.x+v.width+.001&&b.y+b.height<=v.y+v.height+.001})') and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  for k,v in zip(['cx','cy','r'],[1,0,1]):q.fill('#'+k,str(v))
  assert q.locator('svg').count()==0;q.click('#run');assert '原点' in q.locator('#status').inner_text() and q.locator('#t').is_disabled()
  q.click('[data-preset="0,0,1,2,0"]');assert q.locator('svg').count()==2 and not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'3 presets/3 positions, winding, branch cut, stale/near-origin reject, SVG bounds/no overflow')
 b.close()
