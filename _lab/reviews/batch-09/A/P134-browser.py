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
   page.locator('#level').select_option(str(i));cells=page.locator('#board button');s=row['s'];clues=set(x['i'] for x in row['p']['clues'])
   assert cells.count()==len(s);assert page.locator('#board button:disabled').count()==len(clues)
   j=next(k for k in range(len(s)) if k not in clues)
   page.locator('[data-mode="'+str(3-s[j])+'"]').click();cells.nth(j).click();page.locator('#hint').click();assert '无法扩展' in page.locator('#message').inner_text();page.locator('#undo').click()
   for _ in range(len(s)-len(clues)):
    page.locator('#hint').click();h=page.locator('#board .suggest');j=int(h.get_attribute('data-i'));assert page.locator('[data-mode="'+str(s[j])+'"]').get_attribute('aria-pressed')=='true';h.click()
   assert '完成' in page.locator('#status').inner_text()
   for j,v in enumerate(s):assert ('sea' if v==1 else 'land') in cells.nth(j).get_attribute('class')
   page.locator('#undo').click();assert '完成' not in page.locator('#status').inner_text()
   page.locator('#reset').click();assert page.locator('#board .sea').count()==0
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'four actual island/sea completions, clue locks, wrong mark dead-end, hint mode, undo/reset, no errors/network/overflow')
 b.close()
