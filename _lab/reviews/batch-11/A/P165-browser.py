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
  page.goto((p/'index.html').resolve().as_uri())
  for i,row in enumerate(levels):
   page.locator('#level').select_option(str(i));p_=row['p'];s=row['s'];cells=page.locator('#board button');assert cells.count()==p_['n']**2
   assert page.locator('#board button:disabled').count()==sum(bool(x) for x in p_['given'])
   j=p_['given'].index(0);cells.nth(j).click();page.locator('#keys [data-v="'+str(s[j]%p_['n']+1)+'"]').click()
   page.locator('#hint').click();assert '无解' in page.locator('#message').inner_text();page.locator('#undo').click()
   for _ in range(p_['given'].count(0)):
    page.locator('#hint').click();h=page.locator('#board .selected');j=int(h.get_attribute('data-i'))
    assert '可填 '+str(s[j]) in page.locator('#message').inner_text();page.locator('#keys [data-v="'+str(s[j])+'"]').click()
   assert '完成' in page.locator('#status').inner_text()
   assert list(map(int,cells.all_inner_texts()))==s
   page.locator('#undo').click();assert '完成' not in page.locator('#status').inner_text()
   page.locator('#reset').click();assert page.locator('#board button:disabled').count()==sum(bool(x) for x in p_['given'])
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'four actual Latin inequality puzzles, given locks/wrong deadend/hints/complete/undo/reset; no errors/network/overflow')
 b.close()
