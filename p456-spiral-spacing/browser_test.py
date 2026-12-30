import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':970});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for turns,r0,ratio in [(1,1,1.1),(6,100,20),(3,10,8)]:
   for k,v in [('turns',turns),('r0',r0),('ratio',ratio)]:q.fill('#'+k,str(v))
   assert q.locator('#grid svg').count()==0 and q.locator('#point').is_disabled();q.click('#go');assert q.locator('#rows tr').count()==turns+1 and q.locator('#grid svg').count()==2
   for v in [0,100,58]:
    q.locator('#point').evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',v);assert f'{v}%' in q.locator('#status').inner_text()
    assert q.locator('svg path,svg line,svg circle').evaluate_all('(es)=>es.every(e=>{let b=e.getBBox();return b.x>=-0.001&&b.y>=-0.001&&b.x+b.width<=400.001&&b.y+b.height<=400.001})')
  q.fill('#ratio','1');q.click('#go');assert q.locator('#grid svg').count()==0;q.fill('#ratio','8');q.click('#go')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'3 configurations, point slider, valid/invalid stale, all SVG shape bounds, no errors/overflow')
 b.close()
