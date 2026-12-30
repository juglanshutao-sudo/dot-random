import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let p=m.generate(...l);return {p,s:m.solve(p)[0]}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());cells=page.locator('#board [data-i]')
  for i,row in enumerate(levels):
   s=row['s'];page.locator('#level').select_option(str(i));assert cells.count()==len(s)
   page.locator('[data-mode="'+str(3-s[0])+'"]').click();cells.nth(0).click();page.locator('#hint').click();assert '无法扩展' in page.locator('#message').inner_text();page.locator('#undo').click()
   for j in range(len(s)):
    page.locator('#hint').click();h=page.locator('#board .suggest');k=int(h.get_attribute('data-i'));assert page.locator('[data-mode="'+str(s[k])+'"]').get_attribute('aria-pressed')=='true';h.click()
   assert '完成' in page.locator('#status').inner_text() and page.locator('#board g[data-i] line').count()==len(s)
   for j,v in enumerate(s):assert ('反斜线' if v==1 else '正斜线') in cells.nth(j).get_attribute('aria-label')
   page.locator('#undo').click();assert '完成' not in page.locator('#status').inner_text();page.locator('#reset').click();assert not page.locator('#board g[data-i] line').count()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual 4 diagonal forest puzzles, wrong line dead end, hint modes/line counts, undo/reset, no errors/network/overflow')
 b.close()
