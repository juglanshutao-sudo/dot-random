from pathlib import Path
from playwright.sync_api import sync_playwright
import os
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for r in [.2,.99,1,1.01,5]:
   a.locator('#r').fill(str(r))
   for d in [.5,10]:
    a.locator('#d').fill(str(d))
    for t in [0,90,180,360]:
     a.locator('#t').fill(str(t));assert abs(float(a.locator('#ratio').inner_text().split('比值=')[-1])-r)<1e-5
     assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=600&&b.y+b.height<=420})")
  a.locator('#one').click();assert '平分线' in a.locator('#info').inner_text()
  with a.expect_download() as down:a.locator('#download').click()
  assert '<line ' in Path(down.value.path()).read_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 40 ratios, line and SVG export')
 b.close()
