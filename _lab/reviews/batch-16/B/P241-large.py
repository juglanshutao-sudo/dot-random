from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)))
  q.goto(Path('index.html').resolve().as_uri())
  for vals in [(50,.01,1e7),(50,.01,-1e7),(2000,1,1e7),(2000,1,1e-100)]:
   for id,v in zip(['env','eps','q'],vals):q.locator('#'+id).fill(str(v))
   q.locator('#solve').click()
   assert q.locator('#result tr').count()==6
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert q.locator('#plot').evaluate("""s=>{let bb=s.getBBox(),v=s.viewBox.baseVal;return bb.x>=v.x-1&&bb.y>=v.y-1&&bb.x+bb.width<=v.x+v.width+1&&bb.y+bb.height<=v.y+v.height+1}""")
   assert not err
  q.close()
 b.close()
print('PASS radiation extreme legal flux and tiny flux both widths, actual plot bbox')
