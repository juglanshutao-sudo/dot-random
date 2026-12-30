from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,subprocess
p=Path(__file__).parent
levels=json.loads(subprocess.check_output(['node','-e',"let M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>M.level(i))))"],cwd=p))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i,l in enumerate(levels):
   a.locator('#level').select_option(index=i)
   for turn in range(20):
    a.locator('#hint').click();assert a.locator('#submit').is_enabled();a.locator('#submit').click()
    if '解锁成功' in a.locator('#status').inner_text():break
   assert '解锁成功' in a.locator('#status').inner_text() and a.locator('#count').inner_text().endswith('1')
   a.locator('#reset').click();assert a.locator('#submit').is_disabled()
   for x in l['secret']:a.locator(f'[data-sym="{x}"]').click()
   a.locator('#submit').click();assert '解锁成功' in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS four candidate-filtered hint solves and manual repeated-symbol entry')
 b.close()
