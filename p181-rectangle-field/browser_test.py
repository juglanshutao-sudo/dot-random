from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,subprocess
p=Path(__file__).parent
levels=json.loads(subprocess.check_output(['node','-e',"let M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>[M.level(i),M.solve(M.level(i))[0]])))"],cwd=p))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri())
  a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i,(l,s) in enumerate(levels):
   a.locator('#level').select_option(index=i);n=l['n'];a.locator('#hint').click();a.locator('#undo').click()
   for x,y,X,Y in s:
    a.locator(f'[data-i="{y*n+x}"]').click();a.locator(f'[data-i="{Y*n+X}"]').click()
   assert '完成' in a.locator('#status').inner_text()
   a.locator('#remove').click();a.locator('[data-i="0"]').click();assert a.locator('#progress').get_attribute('max')==str(n*n);assert '移除' in a.locator('#status').inner_text()
   a.locator('#undo').click();assert '完成' in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req); print(width,'PASS four unique levels actual click solve, hint undo remove offline')
 b.close()
