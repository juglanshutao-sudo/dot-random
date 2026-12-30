from pathlib import Path
from playwright.sync_api import sync_playwright
import os,cmath,math,re
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900});err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for t,br,bi,c,x,y in [(0,.2,-.4,-1.5,.5,.2),(35,.2,-.4,-1,.5,.5),(90,2,-2,0,-2,-2),(180,-2,2,.5,.2,1),(270,0,0,1,0,1),(360,.1,.2,1.5,-.5,.5)]:
   for id,v in zip(['t','br','bi','c','x','y'],[t,br,bi,c,x,y]):a.locator('#'+id).fill(str(v))
   w0=(cmath.exp(1j*math.radians(t))*complex(x,y)+complex(br,bi))/(c*complex(x,y)+1)
   m=re.search(r'w=([^,]+), ([^；（]+)',a.locator('#info').inner_text());assert abs(complex(float(m[1]),float(m[2]))-w0)<1e-4
   assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=360&&b.y+b.height<=360})")
  for id,v in zip(['t','br','bi','c'],[45,0,0,0]):a.locator('#'+id).fill(str(v))
  paths=a.locator('#dst g path').all()
  assert len(paths)==10
  for path in paths:
   m=re.fullmatch(r'M([^ ]+) ([^L]+)L([^ ]+) (.+)',path.get_attribute('d'));x0,y0,x1,y1=map(float,m.groups());assert math.hypot(x1-x0,y1-y0)>1e-6
  a.locator('#through').click();assert '直线' in a.locator('#info').inner_text()
  a.locator('#x').fill('-1');a.locator('#y').fill('0');assert '未定义' in a.locator('#info').inner_text()
  for id,v in zip(['t','br','bi','c'],[0,1,0,1]):a.locator('#'+id).fill(str(v))
  assert '非可逆' in a.locator('#info').inner_text() and a.locator('#dst circle').count()==0
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS six complex values, line, pole and singular')
 b.close()
