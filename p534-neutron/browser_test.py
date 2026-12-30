import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  paths=q.evaluate("""()=>{let wins={},seed=34;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}for(let k=0;k<400&&Object.keys(wins).length<2;k++){let s=N.start(),path=[];for(let t=0;t<300&&!s.win;t++){let a=[];for(let i=0;i<25;i++)for(let j of N.moves(s,i))a.push([i,j]);let [i,j]=a[rng(a.length)];path.push([i,j]);s=N.play(s,i,j)}if(s.win&&(!wins[s.win]||wins[s.win].length>path.length))wins[s.win]=path}return wins}""")
  assert len(paths)==2
  for win,mvs in paths.items():
   q.locator('#reset').click()
   for i,j in mvs:q.locator(f'#c{i}').click();assert 'target' in q.locator(f'#c{j}').get_attribute('class');q.locator(f'#c{j}').click()
   assert ('蓝方' if win=='1' else '橙方')+'获胜' in q.locator('#status').inner_text()
   q.locator('#undo').click();assert '获胜' not in q.locator('#status').inner_text()
  q.locator('#reset').click();q.locator('#c0').click();assert q.locator('.target').count()>0;assert not e and q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'two terminal replays/undo/reset/targets', {k:len(v) for k,v in paths.items()});q.close()
 b.close()
