from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  paths=q.evaluate("""()=>{let wins={},seed=566;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}for(let k=0;k<150;k++){let s=M.start(),path=[],fly=false;for(let t=0;t<5000&&!s.win;t++){let a=M.moves(s),[i,j]=a[rng(a.length)];if(!s.capture&&!s.reserve[s.turn]&&s.b.filter(v=>v===s.turn).length===3)fly=true;path.push([i,j]);s=M.play(s,i,j)}if(s.win&&fly&&(!wins[s.win]||wins[s.win].length>path.length))wins[s.win]=path}return wins}""")
  assert '1' in paths and '2' in paths
  for win in ['1','2']:
   q.locator('#reset').click();fly=False;cap=False
   for i,j in paths[win]:
    if i>=0:q.locator(f'#c{i}').click()
    assert 'target' in q.locator(f'#c{j}').get_attribute('class');q.locator(f'#c{j}').click();st=q.locator('#status').inner_text();fly|='飞行' in st;cap|='请吃' in st
   assert fly and cap and '获胜' in q.locator('#status').inner_text()
   q.locator('#undo').click();assert '获胜' not in q.locator('#status').inner_text()
  q.locator('#reset').click();assert q.locator('.target').count()==24
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'2 terminal replays/placement/capture/fly/undo/reset', {k:len(v) for k,v in paths.items()});q.close()
 b.close()
