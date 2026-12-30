import os,sys,math
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1])
def case(pg,R,q):
 for key,x in [('R',R),('q',q)]:pg.locator('#'+key).fill(str(x))
 assert pg.locator('#metrics b').count()==0 and pg.locator('#rows tr').count()==0
 pg.locator('#solve').click()
 ri=R*(1-q);rm=(R+ri)/2;A=math.pi*(R*R-ri*ri);J=math.pi/2*(R**4-ri**4);t=R-ri;thin=2*math.pi*rm**3*t;outer=2*math.pi*R**3*t
 vals=list(map(float,pg.locator('#metrics b').all_inner_texts()));expected=[ri,A,J,math.sqrt(J/A)]
 assert len(vals)==4 and all(abs(x-y)<=6e-5*max(1,abs(y)) for x,y in zip(vals,expected)),(vals,expected)
 for row,val in zip(pg.locator('#rows tr').all(),[J,thin,outer]):
  txt=row.locator('td').all_inner_texts();assert abs(float(txt[1])-val)<=6e-5*max(1,abs(val));assert abs(float(txt[2][:-1])-100*(val/J-1))<=6e-5*max(1,abs(100*(val/J-1)))
 assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda x:req.append(x.url));pg.goto((src/'index.html').as_uri())
  for R,q in [(1,.001),(777.7,.002),(25,.63),(1000,1)]:case(pg,R,q)
  pg.locator('#solid').click();assert pg.locator('#rows tr').nth(1).locator('td').nth(2).inner_text()=='-50.000%' and pg.locator('#rows tr').nth(2).locator('td').nth(2).inner_text()=='300.00%'
  pg.locator('#thin').click();assert float(pg.locator('#q').input_value())==.01
  pg.locator('#q').fill('0');assert pg.locator('#metrics b').count()==0;pg.locator('#solve').click();assert pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4 and not err and all(x.startswith('file:') for x in req)
  pg.screenshot(path=str(Path(__file__).resolve().parent/f'p515-review-{w}.png'),full_page=True);pg.close();print(w,'PASS four independent numeric UI cases, thin/solid buttons, stale/invalid/reset, offline SVG')
 b.close()
