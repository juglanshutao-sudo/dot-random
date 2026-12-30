import os
from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for w in (320,1440):
  q=b.new_page(offline=True,viewport={'width':w,'height':900});err=[];q.on('pageerror',lambda e:err.append(str(e)));q.goto(Path('index.html').resolve().as_uri())
  for n,k,cap,init in [(24,10000,2000,'zero'),(24,1,2000,'exact')]:
   q.locator('#n').fill(str(n));q.locator('#kappa').fill(str(k));q.locator('#cap').fill(str(cap));q.locator('#initial').select_option(init);q.locator('#solve').click()
   assert q.locator('#result tr').count()==2
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err
   for id in ['resid','error']:
    assert q.locator('#'+id).evaluate("""s=>{let b=s.getBBox(),v=s.viewBox.baseVal;return b.x>=v.x-1&&b.y>=v.y-1&&b.x+b.width<=v.x+v.width+1&&b.y+b.height<=v.y+v.height+1}""")
  q.close()
 b.close()
print('PASS SPD n24/kappa10000/cap2000, exact initial zero-iterations, both widths SVG plot bbox')
