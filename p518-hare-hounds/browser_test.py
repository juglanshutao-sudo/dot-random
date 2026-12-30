import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
R=json.loads(Path('evidence/replay.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':920});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for winner,row in R.items():
   q.click('#reset')
   for k,(i,j) in enumerate(row['moves']):
    q.click(f'[data-i="{i}"]');assert q.locator(f'[data-i="{j}"]').evaluate('(e)=>e.classList.contains("legal")');q.click(f'[data-i="{j}"]');assert q.locator('#log li').count()==k+1
   assert ('犬方获胜' if winner=='hounds' else '兔方获胜') in q.locator('#status').inner_text();q.click('#undo');assert '获胜' not in q.locator('#status').inner_text()
  q.click('#reset');i,j=R['hare']['moves'][0];q.click(f'[data-i="{i}"]');assert q.locator('.node').evaluate_all('(es)=>es.every(e=>e.getBoundingClientRect().width>=32)') and not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'both hare/hounds full terminal replay, undo/reset, touch hit areas, no overflow/errors')
 b.close()
