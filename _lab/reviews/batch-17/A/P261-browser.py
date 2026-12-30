import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P261-independent.py')),str(p)],text=True).splitlines()[-1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (320,1440):
  page=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for j,L in enumerate(levels):
   n=L['n'];page.select_option('#level',index=j);assert page.locator('#board button').count()==n*n
   a=next(i for i,v in enumerate(L['givens']) if v>=0);z=next(i for i,v in enumerate(L['givens']) if v<0)
   page.click(f'[data-i="{a}"]');assert '锁定' in page.locator('#status').inner_text()
   page.click('#white' if L['solution'][z] else '#black');page.click(f'[data-i="{z}"]');page.click('#hint');assert '无完整解' in page.locator('#status').inner_text();page.click('#undo')
   for i,v in enumerate(L['solution']):
    if L['givens'][i]<0:page.click('#black' if v else '#white');page.click(f'[data-i="{i}"]')
   assert '完成' in page.locator('#status').inner_text();page.click('#undo');page.click('#hint');assert '完成' in page.locator('#status').inner_text();page.click('#reset');assert '未定' in page.locator(f'[data-i="{z}"]').get_attribute('aria-label')
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net
  page.close();print(w,'all four independent two-color solutions, locked/invalid hint/undo/reset')
 b.close()
