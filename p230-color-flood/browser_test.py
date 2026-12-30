from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,subprocess
p=Path(__file__).parent
levels=json.loads(subprocess.check_output(['node','-e',"let M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.shortest(p.board,p.n,p.colors)]})))"],cwd=p))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i,(l,s) in enumerate(levels):
   a.locator('#level').select_option(index=i);assert int(a.locator('[data-k=opt]').inner_text())==len(s);a.locator('#hint').click();assert '最短方案' in a.locator('#status').inner_text()
   for j,x in enumerate(s):a.locator(f'#palette [data-color="{x}"]').click();assert int(a.locator('[data-k=left]').inner_text())==len(s)-j-1
   assert '达到开局最优' in a.locator('#status').inner_text();a.locator('#undo').click();assert int(a.locator('[data-k=left]').inner_text())==1;a.locator(f'#palette [data-color="{s[-1]}"]').click();assert '达到开局最优' in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS four optimal Flood-it routes, actual hint undo source component offline')
 b.close()
