import os,sys,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>({n:l[0],s:m.make(...l)}))))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());cells=page.locator('#board button')
  for li,row in enumerate(levels):
   page.locator('#level').select_option(str(li));n=row['n'];s=row['s'];assert cells.count()==n*n
   first=s[0];cells.nth(first[0]).click();page.locator('#hint').click();assert int(page.locator('#board .next').get_attribute('data-i'))==first[1]
   cells.nth(first[1]).click();page.locator('#undo').click();assert page.locator('#board .used').count()==1
   page.locator('#clear').click();assert page.locator('#board .used').count()==0
   for j,path in enumerate(s):
    if j%2:path=path[::-1]
    for i in path:cells.nth(i).click()
   assert '完成' in page.locator('#status').inner_text() and page.locator('#board .used').count()==n*n
   page.locator('#reset').click();assert not page.locator('#board .used').count()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'four full-cover games, reverse paths, hints, undo/clear/reset, no overflow/errors/network')
 b.close()
