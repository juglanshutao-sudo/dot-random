import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
R=json.loads(Path('evidence/replay.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':950});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  assert q.locator('.piece').count()==16 and q.locator('#pass').is_disabled()
  for k,move in enumerate(R['moves']):
   if move is None:q.click('#pass')
   else:
    i,j=move;q.click(f'[data-i="{i}"]');assert q.locator(f'[data-i="{j}"]').evaluate('(e)=>e.classList.contains("legal")')
    count=q.locator('.piece').count();cap=q.locator(f'[data-i="{j}"] .piece').count();q.click(f'[data-i="{j}"]');assert q.locator('.piece').count()==count-cap
   assert q.locator('#log li').count()==k+1
  stat=q.locator('#status').inner_text();assert ('和棋' if R['end']==3 else ('浅绿获胜' if R['end']==1 else '深色获胜')) in stat;q.click('#undo');assert '获胜' not in q.locator('#status').inner_text() and '和棋' not in q.locator('#status').inner_text();q.click('#reset')
  i,j=R['moves'][0];q.click(f'[data-i="{i}"]');assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'full replay',len(R['moves']),'moves, captures, terminal undo reset, no overflow/errors')
 b.close()
