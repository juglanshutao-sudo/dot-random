from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math,xml.etree.ElementTree as E
p=Path(__file__).parent
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width,name in [(1440,'desktop'),(320,'mobile')]:
  a=b.new_page(viewport={'width':width,'height':900},accept_downloads=True);err=[];req=[];a.on('pageerror',lambda e:err.append(str(e)));a.on('request',lambda r:req.append(r.url));a.goto((p/'index.html').as_uri());a.screenshot(path=str(p/'evidence'/f'{name}.png'),full_page=True)
  for n,k in [(3,1),(5,2),(6,2),(12,4),(48,23),(48,16)]:
   a.locator('#n').fill(str(n));a.locator('#k').fill(str(k));assert a.locator('#plot line.edge').count()==n
   assert int(a.locator('#metrics .stat b').first.inner_text())==math.gcd(n,k)
   assert a.locator('#plot text').evaluate_all('(a)=>a.every(e=>{let b=e.getBBox();return b.x>=0&&b.y>=0&&b.x+b.width<=500&&b.y+b.height<=500})')
  a.locator('#steps').fill('7');assert a.locator('#plot line.edge').count()==7
  with a.expect_download() as dl:a.locator('#export').click()
  r=E.parse(dl.value.path()).getroot();assert len(r.findall('{http://www.w3.org/2000/svg}line'))==7
  a.locator('#penta').click();a.locator('#play').click();a.wait_for_timeout(1200);a.locator('#play').click();v=a.locator('#plot line.edge').count();assert 0<v<5
  a.wait_for_timeout(200);assert a.locator('#plot line.edge').count()==v;a.locator('#all').click();assert a.locator('#plot line.edge').count()==5
  assert a.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);print(width,'PASS cyclic edges/components and extreme labels, partial SVG, play/pause')
 b.close()
