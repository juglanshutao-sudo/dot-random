import math,os,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1])
def case(pg,v):
 for key,x in zip(['m1','m2','R','I'],v):pg.locator('#'+key).fill(str(x))
 assert pg.locator('#metrics b').count()==0
 pg.locator('#solve').click()
 m1,m2,R,I=v;g=9.81;a=(m2-m1)*g/(m1+m2+I/R**2)
 expected=[a,(m2-m1)*g/(m1+m2),m1*(g+a),m2*(g-a)];actual=list(map(float,pg.locator('#metrics b').all_inner_texts()))
 assert len(actual)==4 and all(abs(x-y)<6e-5*max(1,abs(y)) for x,y in zip(actual,expected)),(actual,expected)
 assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda x:req.append(x.url));pg.goto((src/'index.html').as_uri())
  for v in [(1.2,3.7,.13,.07),(9.9,.11,.03,.9),(.1,.1,.01,1),(2,8,1,0)]:case(pg,v)
  pg.locator('#equal').click();assert float(pg.locator('#metrics b').first.inner_text())==0
  pg.locator('#light').click();b1=pg.locator('#metrics b').all_inner_texts();assert b1[2]==b1[3]
  pg.locator('#m1').fill('0');assert pg.locator('#metrics b').count()==0;pg.locator('#solve').click();assert pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4;assert not err and all(x.startswith('file:') for x in req)
  pg.screenshot(path=str(Path(__file__).resolve().parent/f'p499-review-{w}.png'),full_page=True);pg.close();print(w,'PASS four independent numeric points, balance/light modes, stale/invalid/reset, offline SVG')
 b.close()
