from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  q.locator('#square').click();assert '16.000000' in q.locator('#metrics').inner_text();assert '等式' in q.locator('#status').inner_text()
  q.locator('#off').click();assert '不等式' in q.locator('#status').inner_text()
  q.locator('#b').fill('190');assert not q.locator('#metrics').inner_text();q.locator('#run').click();assert '请保持' in q.locator('#status').inner_text()
  q.locator('#square').click()
  for a,c,d in [(1,2,359),(70,165,270),(190,220,350)]:
   for key,v in zip(['b','c','d'],[a,c,d]):q.locator('#'+key).fill(str(v))
   q.locator('#run').click();assert q.locator('#plot line').count()==6
  q.locator('#off').click();assert q.locator('#plot').evaluate('s=>[...s.querySelectorAll("text")].every(e=>{let b=e.getBBox();return b.x>=0&&b.x+b.width<=440&&b.y>=0&&b.y+b.height<=400})')
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'square/off-circle/stale/invalid/three angles/no overflow');q.close()
 b.close()
