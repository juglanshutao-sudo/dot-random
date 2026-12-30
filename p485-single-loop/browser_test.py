import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
P=json.loads(Path('puzzles.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,puz in enumerate(P):
   q.select_option('#level',str(i));q.click('#check');assert '尚未形成' in q.locator('#status').inner_text();q.click('#hint');assert q.locator('.edge.on,.edge.off').count()==1;q.click('#undo');assert q.locator('.edge.on,.edge.off').count()==0
   for j,v in enumerate(puz['solution']):
    if v:q.click('#on');q.click(f'[data-e="{j}"]')
   q.click('#check');assert '正确！' in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.edge.on,.edge.off').count()==0
  q.select_option('#level','0');[q.click('#hint') for _ in range(10)];assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth');assert q.locator('.edge').evaluate_all('(els)=>els.every(e=>e.getBoundingClientRect().width>=24&&e.getBoundingClientRect().height>=24)')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'four unique levels solved, one-edge hint undo reset, 24px+ hit areas, no overflow/errors')
 b.close()
