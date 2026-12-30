import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P182-independent.py')),str(p)],text=True).splitlines()[-1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for j,L in enumerate(levels):
   n=L['n'];page.select_option('#level',index=j);assert page.locator('#board button').count()==n*n
   page.click('[data-i="0"]');page.click('[data-i="1"]');assert '冲突' in page.locator('#status').inner_text();page.click('#undo')
   # Mark a required star excluded, hint must expose no solution.
   page.click('#dot');page.click(f'[data-i="{L["solution"][0]}"]');page.click('#hint');assert '无解' in page.locator('#status').inner_text();page.click('#undo');page.click('#star')
   for i in L['solution']:page.click(f'[data-i="{i}"]')
   assert '完成' in page.locator('#status').inner_text()
   page.click('#undo');page.click('#hint');assert '完成' in page.locator('#status').inner_text()
   page.click('#reset');assert page.locator('#progress').get_attribute('value')=='0'
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net,(err,net)
  page.close();print(width,'four boards permutation oracle manual solve, illegal adjacency, excluded true star deadend, undo/hint/reset')
 b.close()
