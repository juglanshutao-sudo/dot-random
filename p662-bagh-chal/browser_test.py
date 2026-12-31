from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':900});e=[];q.on('pageerror',lambda err:e.append(str(err)));q.route('http**/*',lambda r:r.abort());q.goto(Path('index.html').resolve().as_uri())
  paths=q.evaluate("""()=>{let wins={},seed=662;function rng(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}for(let k=0;k<160;k++){let s=B.start(),path=[];while(!s.win){let a=B.moves(s),m;if(k%2===0&&s.turn===2){let best=Infinity,c=[];for(let v of a){let n=B.play(s,v[0],v[1]),q=B.moves(n),score=n.win===2?-100000:q.filter(v=>v[2]>=0).length*100+q.length;if(score<best){best=score;c=[v]}else if(score===best)c.push(v)}m=c[rng(c.length)]}else m=a[rng(a.length)];path.push(m);s=B.play(s,m[0],m[1])}if(s.win<3&&(!wins[s.win]||wins[s.win].length>path.length))wins[s.win]=path}return wins}""")
  assert '1' in paths and '2' in paths
  for win in ['1','2']:
   q.locator('#reset').click();assert q.locator('.target').count()==21
   for i,j,c in paths[win]:
    if i>=0:q.locator(f'#c{i}').click()
    assert 'target' in q.locator(f'#c{j}').get_attribute('class');q.locator(f'#c{j}').click()
   assert '获胜' in q.locator('#status').inner_text();q.locator('#undo').click();assert '获胜' not in q.locator('#status').inner_text()
  q.locator('#reset').click();assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not e
  q.screenshot(path=f'evidence/{"desktop" if w==1440 else "mobile"}.png',full_page=True);print('PASS',w,'both terminal paths/placement/jump/undo/reset/no overflow',{k:len(v) for k,v in paths.items()});q.close()
 b.close()
