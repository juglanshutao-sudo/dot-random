import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let v=m.generate(...l);return {v,s:m.enumerate(v)[0]}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());cells=page.locator('#board button')
  for li,row in enumerate(levels):
   page.locator('#level').select_option(str(li));v=row['v'];s=row['s'];w=v['w'];n=len(v['nums'])
   assert cells.count()==n;good=set(map(frozenset,s))
   wrong=next((i,j) for i in range(n) for j in range(i+1,n) if abs(i%w-j%w)+abs(i//w-j//w)==1 and frozenset((i,j)) not in good)
   cells.nth(wrong[0]).click();cells.nth(wrong[1]).click();page.locator('#hint').click();assert '无法完成' in page.locator('#message').inner_text();page.locator('#undo').click()
   for k in range(len(s)):
    page.locator('#hint').click();h=page.locator('#board .suggest');assert h.count()==2
    i,j=[int(h.nth(z).get_attribute('data-i')) for z in range(2)]
    assert frozenset((i,j)) in good
    cells.nth(i).click();cells.nth(j).click();assert page.locator('#inventory .used').count()==k+1
   assert '完成' in page.locator('#status').inner_text()
   page.locator('#reset').click();assert page.locator('#inventory .used').count()==0
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'dead end/undo, four actual complete tilings and inventory, reset, no errors/network/overflow')
 b.close()
