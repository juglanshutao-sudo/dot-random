import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);levels=json.loads(subprocess.check_output(['python',str(Path(__file__).with_name('P181-independent.py')),str(p)],text=True).splitlines()[-1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);page.goto((p/'index.html').resolve().as_uri())
  for i,L in enumerate(levels):
   n=L['n'];page.select_option('#level',index=i);assert page.locator('#board button').count()==n*n
   # Entire board necessarily invalid.
   page.locator('#board button').first.click();page.locator('#board button').last.click();assert '错误' in page.locator('#status').inner_text();assert page.locator('#progress').get_attribute('value')=='0'
   for x1,y1,x2,y2 in L['solution']:
    page.locator(f'[data-i="{y1*n+x1}"]').click();page.locator(f'[data-i="{y2*n+x2}"]').click()
   assert '完成' in page.locator('#status').inner_text()
   page.click('#remove');page.locator('#board button').first.click();assert '完成' not in page.locator('#status').inner_text();page.click('#undo');assert '完成' in page.locator('#status').inner_text()
   page.click('#reset');page.click('#hint');assert int(page.locator('#progress').get_attribute('value'))>0
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth') and not err and not net,(err,net)
  page.close();print(width,'four unique boards manual exact-cover solve, reject whole board, remove/undo/reset/hint')
 b.close()
