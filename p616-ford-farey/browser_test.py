from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for n in ['1','2','5','10','20']:
   q.locator('#n').select_option(n);assert '相切' in q.locator('#status').inner_text()
   q.locator('#a').select_option('0');q.locator('#next').click();assert '两圆相切' in q.locator('#status').inner_text();q.locator('#view').select_option('pair')
   q.locator('#b').select_option('0');assert '不同分数' in q.locator('#status').inner_text();assert not q.locator('#metrics').inner_text()
  q.locator('#n').select_option('8');q.locator('#a').select_option('0');last=str(q.locator('#b option').count()-1);q.locator('#b').select_option(last);assert '两圆相切' in q.locator('#status').inner_text();assert '相邻\n否' in q.locator('#metrics').inner_text()
  q.locator('#a').select_option('1');q.locator('#b').select_option('3');assert '不相切' in q.locator('#status').inner_text()
  q.locator('#view').select_option('full');q.locator('#next').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'5 orders/adjacent/nonadjacent tangent/equal guard/zoom/no overflow');q.close()
 b.close()
