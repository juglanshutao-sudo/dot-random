from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,re
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for A in [1,5]:
   a.locator('#a').fill(str(A))
   for r in [.1,.62,1]:
    a.locator('#r').fill(str(r))
    for t in [0,30,90,180,270,360]:
     a.locator('#t').fill(str(t));info=a.locator('#info').inner_text();assert abs(float(re.search('PF1\\+PF2=([^（]+)',info)[1])-2*A)<1e-6 and abs(float(info.split('F1′F2=')[1])-2*A)<1e-6
     assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=600&&b.y+b.height<=420})")
  a.locator('#circle').click();assert 'F1=F2' in a.locator('#diagram').text_content()
  with a.expect_download() as down:a.locator('#download').click()
  assert '<ellipse ' in Path(down.value.path()).read_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 36 locus inputs, coincident foci, SVG export')
 b.close()
