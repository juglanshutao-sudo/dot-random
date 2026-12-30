import math, os, sys, re
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1])
def test(pg,v):
 for key,x in zip(['n1','n0','A','i'],v):pg.locator('#'+key).fill(str(x))
 assert pg.locator('#metrics b').count()==0 and pg.locator('#rows tr').count()==0
 pg.locator('#solve').click();n1,n0,A,i=v;eta=n1/n0
 r1=math.degrees(math.asin(math.sin(math.radians(i))/eta));r2=A-r1;w=eta*math.sin(math.radians(r2))
 vals=pg.locator('#rows td:nth-child(2)').all_inner_texts()
 assert abs(float(vals[0][:-1])-r1)<6e-6
 assert abs(float(vals[1][:-1])-r2)<6e-6
 if abs(w)<1-1e-10:
  ex=math.degrees(math.asin(w));assert abs(float(vals[2][:-1])-ex)<6e-6
  assert abs(float(pg.locator('#metrics b').nth(3).inner_text()[:-1])-(i+ex-A))<6e-6
 else:assert '全反射' in pg.locator('#details').inner_text() or '临界' in pg.locator('#details').inner_text()
 assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda x:req.append(x.url));pg.goto((src/'index.html').as_uri())
  for v in [(1.15,1.0,10,70),(1.55,1.03,47,58),(2.9,1,80,45),(1.51,1,60,48)]:test(pg,v)
  pg.locator('#minangle').click();a=pg.locator('#metrics b').all_inner_texts();assert a[1]==a[3]
  pg.locator('#n1').fill('0');assert pg.locator('#metrics b').count()==0;pg.locator('#solve').click();assert pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4;assert not err and all(x.startswith('file:') for x in req)
  pg.screenshot(path=str(Path(__file__).resolve().parent/f'p498-review-{w}.png'),full_page=True);pg.close();print(w,'PASS four independent numeric UI points incl signed exit and TIR, min button, stale, invalid, offline SVG')
 b.close()
