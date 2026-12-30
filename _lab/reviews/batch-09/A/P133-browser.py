import os,sys,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.patterns.map((r,i)=>{let p=m.generate(r,m.seeds[i]);return {p,s:m.solve(p)[0]}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for i,row in enumerate(levels):
   page.locator('#level').select_option(str(i));cells=page.locator('#board button')
   assert cells.count()==len(row['p']['ids'])
   def cell(j):return page.locator('#board [data-i="'+str(j)+'"]')
   wrong=next(j for j in row['p']['ids'] if j not in row['s']);cell(wrong).click();page.locator('#hint').click();assert '无法扩展' in page.locator('#message').inner_text();page.locator('#undo').click()
   for _ in row['s']:
    page.locator('#hint').click();h=page.locator('#board .suggest');j=int(h.get_attribute('data-i'));assert j in row['s'];h.click()
   assert '完成' in page.locator('#status').inner_text() and page.locator('#board .lit').count()==len(row['p']['ids'])
   cell(row['s'][0]).click();assert '完成' not in page.locator('#status').inner_text()
   page.locator('#undo').click();assert '完成' in page.locator('#status').inner_text()
   page.locator('#reset').click();assert '0/' in page.locator('#status').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'four actual complete lighting boards, wrong bulb/dead end, undo, toggle/remove/hint and reset, no errors/network/overflow')
 b.close()
