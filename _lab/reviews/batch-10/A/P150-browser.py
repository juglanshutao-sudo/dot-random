import os,sys,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)[0]}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for i,row in enumerate(levels):
   page.locator('#level').select_option(str(i));v=row['p'];s=row['s']
   assert page.locator('#board .tree').count()==len(s)
   page.locator('[data-mode="2"]').click();page.locator('#board [data-i="'+str(s[0])+'"]').click();page.locator('#hint').click();assert '不能扩展' in page.locator('#message').inner_text();page.locator('#undo').click()
   for _ in s:
    page.locator('#hint').click();h=page.locator('#board .suggest');j=int(h.get_attribute('data-i'));assert j in s;h.click()
   assert '完成' in page.locator('#status').inner_text()
   got=page.locator('#board .tent').evaluate_all('els=>els.map(e=>+e.dataset.i)');assert sorted(got)==s
   page.locator('#undo').click();assert '完成' not in page.locator('#status').inner_text()
   page.locator('#reset').click();assert not page.locator('#board .tent').count()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'four correct tent grids, grass blocks unique tent→no solution, hints/place/undo/reset, no overflow/errors/network')
 b.close()
