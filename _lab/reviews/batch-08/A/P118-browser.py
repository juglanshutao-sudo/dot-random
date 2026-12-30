import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.layouts.map((x,i)=>{let p=m.generate(x,m.seeds[i]);return {p,s:m.solve(p)[0]}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri());cells=page.locator('#board [data-i]')
  for li,row in enumerate(levels):
   l=row['p'];s=row['s'];page.locator('#level').select_option(str(li));assert cells.count()==len(l['points'])
   wrong=next((i,j) for i in range(len(l['points'])) for j in range(i+1,len(l['points'])) if [i,j] not in l['edges'])
   cells.nth(wrong[0]).click();cells.nth(wrong[1]).click();assert '最近' in page.locator('#message').inner_text()
   counts=[0]*len(s)
   for j in range(sum(s)):
    page.locator('#hint').click();h=page.locator('#board .suggest');assert h.count()==2
    i,k=sorted(int(h.nth(t).get_attribute('data-i')) for t in range(2));edge=l['edges'].index([i,k]);assert counts[edge]<s[edge]
    cells.nth(i).click();cells.nth(k).click();counts[edge]+=1
    assert page.locator('#board line[stroke-width="5"]').count()==sum(counts)
   assert counts==s and '完成' in page.locator('#status').inner_text()
   # Explicit dismantle mode: remove one from an existing bridge, undo restores,
   # then remove again and ask hint; hint switches to construction mode.
   edge=next((i for i,v in enumerate(s) if v==2),next(i for i,v in enumerate(s) if v))
   aa,bb=l['edges'][edge]
   page.locator('#remove').click();assert page.locator('#remove').get_attribute('aria-pressed')=='true'
   cells.nth(aa).click();cells.nth(bb).click()
   assert page.locator('#board line[stroke-width="5"]').count()==sum(s)-1
   page.locator('#undo').click();assert page.locator('#board line[stroke-width="5"]').count()==sum(s) and '完成' in page.locator('#status').inner_text()
   cells.nth(aa).click();cells.nth(bb).click();assert '完成' not in page.locator('#status').inner_text()
   page.locator('#hint').click();assert page.locator('#remove').get_attribute('aria-pressed')=='false'
   assert page.locator('#board .suggest').count()==2
   cells.nth(aa).click();cells.nth(bb).click();assert '完成' in page.locator('#status').inner_text()
   page.locator('#reset').click();assert page.locator('#board line[stroke-width="5"]').count()==0
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual four full bridge layouts, wrong non-neighbor, single/double line counts, dismantle, hints, undo/reset, no error/network/overflow')
 b.close()
