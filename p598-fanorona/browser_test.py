from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  paths=q.evaluate("""()=>{let wins={},seed=598;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}for(let k=0;k<150;k++){let s=F.start(),path=[],dual=false;for(let t=0;t<3000&&!s.win;t++){let a=F.moves(s),m=a[rng(a.length)],q=a.filter(v=>v[0]===m[0]&&v[1]===m[1]);if(q.length>1)dual=true;path.push([...m,q.length>1]);s=F.play(s,...m.slice(0,3))}if(s.win&&dual&&(!wins[s.win]||wins[s.win].length>path.length))wins[s.win]=path}return wins}""")
  assert '1' in paths and '2' in paths
  for win in ['1','2']:
   q.locator('#reset').click();dual=False
   for i,j,kind,take,both in paths[win]:
    if kind=='E':q.locator('#end').click()
    else:
     q.locator(f'#c{i}').click();assert 'target' in q.locator(f'#c{j}').get_attribute('class');q.locator(f'#c{j}').click()
     if both:q.locator('#approach' if kind=='A' else '#withdraw').click();dual=True
   assert dual and '获胜' in q.locator('#status').inner_text();q.locator('#undo').click();assert '获胜' not in q.locator('#status').inner_text()
  q.locator('#reset').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'2 terminal replays/dual choice/undo/reset',{k:len(v) for k,v in paths.items()});q.close()
 b.close()
