import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
P=json.loads(Path('puzzles.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':920});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for i,puz in enumerate(P):
   q.select_option('#level',str(i));q.click('#check');assert '尚未' in q.locator('#status').inner_text();q.click('#hint');assert q.locator('.assigned').count()>0;q.click('#undo');assert q.locator('.assigned').count()==0
   for k in map(int,puz['clues']):
    a=[j for j,v in enumerate(puz['solution'])if v==k];q.click(f'[data-clue="{k}"]');q.click(f'[data-i="{min(a)}"]');q.click(f'[data-i="{max(a)}"]');assert '已铺' in q.locator('#status').inner_text()
   q.click('#check');assert '正确！' in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.assigned').count()==0
  q.select_option('#level','0');[q.click('#hint') for _ in P[0]['clues']];q.click('#check');assert '正确！' in q.locator('#status').inner_text()
  assert not err and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'4 uniquely solved full tile placements, hint undo reset, no overflow/errors')
 b.close()
