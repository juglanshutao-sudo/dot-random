from pathlib import Path
from playwright.sync_api import sync_playwright
import os,subprocess,json
p=Path(__file__).parent
paths=json.loads(subprocess.check_output(['node','-e',"let M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>M.solve(M.level(i)))))"],cwd=p))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i,path in enumerate(paths):
   a.locator('#level').select_option(index=i);a.locator('#hint').click();assert '提示' in a.locator('#status').inner_text()
   for f,mid,t in path:a.locator(f'[data-i="{f}"]').click();a.locator(f'[data-i="{t}"]').click()
   assert '完成' in a.locator('#status').inner_text();a.locator('#undo').click();assert '完成' not in a.locator('#status').inner_text();a.locator('#hint').click()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS four complete jump paths, hint undo')
 b.close()
