import os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  page.locator('#n').fill('30000');page.locator('#seed').fill('4294967295');page.locator('#collision').click()
  table=page.locator('#table tbody tr').evaluate_all('rs=>rs.map(r=>Array.from(r.cells,c=>+c.textContent))')
  assert len(table)==128 and sum(r[1] for r in table)==30000
  assert all(e==30000 and error==30000-real for _,real,e,error in table)
  assert '真实 0，估计 30000' in page.locator('#detail').inner_text()
  assert page.locator('#chart rect').count()==256
  page.locator('#key').fill('');assert '请输入' in page.locator('#detail').inner_text()
  page.locator('#key').fill('0');assert '键 0' in page.locator('#detail').inner_text()
  for k,v in [('w',''),('d',''),('n','0'),('seed','')]:
   page.locator('#'+k).fill(v);assert not page.locator('#table').inner_text()
   page.locator('#run').click();assert not page.locator('#table').inner_text()
   page.locator('#'+k).fill({'w':'1','d':'4','n':'30000','seed':'0'}[k]);page.locator('#run').click();assert page.locator('#table tbody tr').count()==128
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'30000 collision, actual all 128 table rows, valid zero and empty rejection, no errors/network/overflow')
 b.close()
