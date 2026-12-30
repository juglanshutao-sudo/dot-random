from pathlib import Path
from playwright.sync_api import sync_playwright
import os,mpmath as mp,re
p=Path(__file__).parent;mp.mp.dps=50
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for k in [-4,0,2.3,4]:
   a.locator('#a').fill(str(k))
   for L in [0,.8,2]:
    a.locator('#l').fill(str(L))
    for t in [0,100]:
     a.locator('#t').fill(str(t));s=mp.mpf(str(L))*t/100;q=mp.quad(lambda z:mp.exp(1j*k*z*z/2),[0,s])
     info=a.locator('#info').inner_text();xy=re.search(r'x=([^；]+)；y=(.+)',info)
     assert abs(float(xy[1])-float(q.real))<1e-6 and abs(float(xy[2])-float(q.imag))<1e-6
     assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=600&&b.y+b.height<=420})")
  a.locator('#zero').click();assert 'κ=0' in a.locator('#info').inner_text()
  with a.expect_download() as down:a.locator('#download').click()
  assert '<polyline ' in Path(down.value.path()).read_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 24 high precision integral cases, straight line and SVG')
 b.close()
