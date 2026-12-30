from pathlib import Path
from playwright.sync_api import sync_playwright
import os,json,subprocess
p=Path(__file__).parent
levels=json.loads(subprocess.check_output(['node','-e',"let M=require('./core.js');console.log(JSON.stringify(Array.from({length:4},(_,i)=>[M.level(i),M.partition(M.level(i))])))"],cwd=p))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for i,(l,s) in enumerate(levels):
   a.locator('#level').select_option(index=i);a.locator('#hint').click();assert a.locator('#board .sel').count()==3;a.locator('#check').click();a.locator('#undo').click()
   for g in s:
    for j in g:a.locator(f'[data-id="{j}"]').click()
    a.locator('#check').click()
   assert '完成' in a.locator('#status').inner_text();assert a.locator('#board button').count()==0;a.locator('#undo').click();a.locator('#hint').click();a.locator('#check').click();assert '完成' in a.locator('#status').inner_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 4 full card partitions, hints, score, undo, offline')
 b.close()
