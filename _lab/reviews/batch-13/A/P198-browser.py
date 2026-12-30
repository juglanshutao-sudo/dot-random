import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P198-independent.py')),str(p)],text=True).splitlines()[-1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for j,L in enumerate(levels):
   n=L['n'];page.select_option('#level',index=j);assert page.locator('#board button').count()==n*n
   a=next(i for i,v in enumerate(L['givens']) if v);z=next(i for i,v in enumerate(L['givens']) if not v)
   page.click(f'[data-i="{a}"]');page.click('[data-num="0"]');assert '不能编辑' in page.locator('#status').inner_text()
   page.click(f'[data-i="{z}"]');page.click(f'[data-num="{n*n}"]');assert '冲突' in page.locator('#status').inner_text();page.click('#hint');assert '无解' in page.locator('#status').inner_text();page.click('#undo')
   for i,v in enumerate(L['solution']):
    if not L['givens'][i]:page.click(f'[data-i="{i}"]');page.click(f'[data-num="{v}"]')
   assert '完成' in page.locator('#status').inner_text();page.click('#undo');page.click('#hint');assert '完成' in page.locator('#status').inner_text()
   page.click('#reset');assert '空' in page.locator(f'[data-i="{z}"]').get_attribute('aria-label')
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(width,'four unique Fillomino manual solutions, given lock, impossible island, hint/undo/reset')
 b.close()
