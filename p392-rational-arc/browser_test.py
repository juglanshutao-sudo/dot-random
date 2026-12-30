from pathlib import Path
from playwright.sync_api import sync_playwright
import os,re,math
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for R in [1,5]:
   a.locator('#r').fill(str(R))
   for sweep in [10,90,170]:
    a.locator('#s').fill(str(sweep))
    for rot in [0,180,360]:
     a.locator('#a').fill(str(rot));a.locator('#exact').click()
     for t in [0,.5,1]:
      a.locator('#t').fill(str(t));info=a.locator('#info').inner_text();assert abs(float(re.search('精确 w=([^；]+)',info)[1])-math.cos(math.radians(sweep/2)))<1e-7
      assert float(re.search('最大径向误差 ([^；]+)',info)[1])<1e-12;assert abs(float(info.split('t点模长 ')[1])-R)<1e-7
      assert a.evaluate("Array.from(document.querySelectorAll('svg text')).every(x=>{let b=x.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=420&&b.y+b.height<=420})")
  a.locator('#w').fill('1.5');assert float(re.search('最大径向误差 ([^；]+)',a.locator('#info').inner_text())[1])>0
  with a.expect_download() as down:a.locator('#download').click()
  assert '<polyline ' in Path(down.value.path()).read_text()
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(x.startswith('file:') for x in req);print(width,'PASS 54 exact arc values, altered weight and SVG')
 b.close()
