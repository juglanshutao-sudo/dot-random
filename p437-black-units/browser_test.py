import os,json
from pathlib import Path
from playwright.sync_api import sync_playwright
P=json.loads(Path('puzzles.json').read_text())
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  q=b.new_page(viewport={'width':w,'height':920});errs=[];q.on('pageerror',lambda e:errs.append(str(e)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  for k,puz in enumerate(P):
   q.select_option('#level',str(k));q.click('#check');assert '待定格' in q.locator('#status').inner_text()
   q.click('#hint');assert q.locator('.cell.black,.cell.white').count()==1;q.click('#undo');assert q.locator('.cell.black,.cell.white').count()==0
   for i,v in enumerate(puz['solution']):
    if str(i) not in puz['clues']:
     q.click('#black' if v else '#white');q.click(f'[data-i="{i}"]')
   q.click('#check');assert '解答正确' in q.locator('#status').inner_text();q.click('#reset');assert q.locator('.cell.black,.cell.white').count()==0
  q.select_option('#level','0');q.click('#hint');q.click('#hint');q.click('#hint')
  assert not errs and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path='evidence/'+('desktop' if w==1440 else 'mobile')+'.png',full_page=True);q.close();print(w,'4 original puzzles, all solved, hint/undo/reset, no overflow/errors')
 b.close()
