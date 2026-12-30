import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.patterns.map((p,i)=>{let v=m.generate(p,m.seeds[i]);return {v,s:m.enumerate(v)[0]}})))";levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for li,row in enumerate(levels):
   page.locator('#level').select_option(str(li));ids=row['v']['ids'];s=row['s'];cells=page.locator('#board button');assert cells.count()==len(ids)
   i=ids[0];wrong=(s[str(i)]%9)+1;page.locator('#board [data-i="'+str(i)+'"]').click();page.locator('#keys [data-v="'+str(wrong)+'"]').click();page.locator('#hint').click();assert '无解' in page.locator('#message').inner_text();page.locator('#undo').click()
   for _ in ids:
    page.locator('#hint').click();i=page.locator('#board .selected').get_attribute('data-i');assert '填写 '+str(s[i]) in page.locator('#message').inner_text()
    page.locator('#keys [data-v="'+str(s[i])+'"]').click()
   assert '完成' in page.locator('#status').inner_text();page.locator('#reset').click();assert '0/' in page.locator('#status').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'all four puzzles, wrong digit global dead end, undo, actual hints/keypad and whole sums, reset, no network/errors/overflow')
 b.close()
