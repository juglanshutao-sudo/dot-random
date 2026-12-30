from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,re
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for row in [[0,0,90,0],[23,45,-130,-35],[179,89,-179,-89],[1,0,2,0],[180,45,-179,45],[-35,20,72,50]]:
   for id,v in zip(['pl','pb','ql','qb'],row):a.locator('#'+id).fill(str(v))
   x,y,u,v=map(math.radians,row);d=math.acos(max(-1,min(1,math.sin(y)*math.sin(v)+math.cos(y)*math.cos(v)*math.cos(x-u))));assert abs(float(re.search('球面弧长 ([^；]+)',a.locator('#info').inner_text())[1])-d)<1e-6
   a.locator('#face').click();assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=480&&b.y+b.height<=480})")
  for id,v in zip(['pl','pb','ql','qb'],[0,0,180,0]):a.locator('#'+id).fill(str(v))
  assert a.locator('#download').is_disabled() and '对跖' in a.locator('#info').inner_text()
  a.locator('#reset').click()
  with a.expect_download() as down:a.locator('#download').click()
  assert '<path ' in Path(down.value.path()).read_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS six independent distances, camera rotation, antipodal and SVG')
 b.close()
