from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for row in [[0,0,60,-35],[30,30,-20,-20],[15,4,50,72],[-90,30,10,80],[94,0,94,1],[1,0,95,1],[95,0,-95,0]]:
   for id,v in zip(['px','py','qx','qy'],row):a.locator('#'+id).fill(str(v))
   x,y,u,v=[i/100 for i in row];dist=math.acosh(1+2*((x-u)**2+(y-v)**2)/((1-x*x-y*y)*(1-u*u-v*v)));assert abs(float(a.locator('#info').inner_text().split('双曲距离 ')[1])-dist)<1e-5
   assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=480&&b.y+b.height<=480})")
  a.locator('#px').fill('95');a.locator('#py').fill('95');assert a.locator('#download').is_disabled() and a.locator('svg polyline').count()==0
  a.locator('#diam').click();assert '直径' in a.locator('#info').inner_text()
  with a.expect_download() as down:a.locator('#download').click()
  assert '<polyline ' in Path(down.value.path()).read_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 7 independent distances, diameter, invalid and SVG')
 b.close()
