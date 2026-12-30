import sys,os,json,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.maps.map(r=>{let g=m.graph(r);return {names:g.names,edges:g.edges,k:m.minimum(g)}})))"
levels=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  for i,l in enumerate(levels):
   page.locator('#level').select_option(str(i));assert page.locator('#palette button').count()==l['k']+1
   a,c=l['edges'][0]
   page.locator('#board [data-region="'+a+'"]').first.click();page.locator('#board [data-region="'+c+'"]').first.click()
   assert page.locator('#board .conflict').count()>0
   page.locator('#hint').click();assert '无解' in page.locator('#message').inner_text()
   page.locator('#undo').click();assert not page.locator('#board .conflict').count()
   for _ in range(len(l['names'])-1):
    page.locator('#hint').click();h=page.locator('#board .hint');assert h.count()>0;h.first.click()
   assert '完成' in page.locator('#status').inner_text()
   paint={}
   for n in l['names']:paint[n]=page.locator('#board [data-region="'+n+'"]').first.get_attribute('aria-label').split(' 色 ')[1]
   assert all(paint[a]!=paint[c] for a,c in l['edges'])
   page.locator('#reset').click();assert '0/' in page.locator('#status').inner_text()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'real minimum-color palettes, four maps solved, conflicts/dead-end/undo/reset, no error/network/overflow')
 b.close()
