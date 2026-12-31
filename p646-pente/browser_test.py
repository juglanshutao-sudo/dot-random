from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  paths=q.evaluate("""()=>{let wins={},seed=646;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}for(let k=0;k<160;k++){let s=P.start(),path=[];while(!s.win){let a=P.moves(s),c=a.filter(i=>P.play(s,i).captured.length),opts=c.length&&k%2?c:a,i=opts[rng(opts.length)];path.push(i);s=P.play(s,i)}if(s.win<3&&(!wins[s.why]||wins[s.why].length>path.length))wins[s.why]=path}return wins}""")
  assert '夹满五对' in paths and '连成五子或更多' in paths
  for how,mvs in paths.items():
   q.locator('#reset').click();assert q.locator('#c40').is_enabled() and q.locator('#c0').is_disabled()
   for i in mvs:q.locator(f'#c{i}').click()
   assert how in q.locator('#status').inner_text() and '获胜' in q.locator('#status').inner_text();q.locator('#undo').click();assert '获胜' not in q.locator('#status').inner_text()
  q.locator('#reset').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'five-in-row and five-pair terminals/undo/reset/no overflow', {k:len(v) for k,v in paths.items()});q.close()
 b.close()
