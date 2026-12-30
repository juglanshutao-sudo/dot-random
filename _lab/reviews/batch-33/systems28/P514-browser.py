import os,sys,math
from pathlib import Path
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1])
def case(pg,v):
 for key,x in zip(['L','E','I','F','M'],v):pg.locator('#'+key).fill(str(x))
 assert pg.locator('#metrics b').count()==0 and pg.locator('#rows tr').count()==0
 pg.locator('#solve').click();L,E,I,F,M=v;EI=E*1e9*I*1e-12
 def simp(f,x):return x*(f(0)+4*f(x/2)+f(x))/6
 def expected(x):
  a=simp(lambda u:(x-u)*F*(L-u)/EI,x)*1000;b=simp(lambda u:(x-u)*M/EI,x)*1000;t=simp(lambda u:(F*(L-u)+M)/EI,x);return [a,b,a+b,t]
 vals=list(map(float,pg.locator('#metrics b').all_inner_texts()));assert len(vals)==4 and all(abs(x-y)<=6e-5*max(1,abs(y)) for x,y in zip(vals,expected(L))),(vals,expected(L))
 for row in pg.locator('#rows tr').all():
  a=list(map(float,row.locator('td').all_inner_texts()));assert all(abs(x-y)<=6e-5*max(1,abs(y)) for x,y in zip(a[1:],expected(L*a[0])))
 assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert pg.locator('svg text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.x+b.width<=v.x+v.width&&b.y>=v.y&&b.y+b.height<=v.y+v.height})')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);err=[];req=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.on('request',lambda x:req.append(x.url));pg.goto((src/'index.html').as_uri())
  for v in [(.75,70,100000,12,-6),(2,1,1000,-100,100),(.1,250,100000000,0,99),(1,70,100000,0,0)]:case(pg,v)
  pg.locator('#cancel').click();assert abs(float(pg.locator('#metrics b').nth(2).inner_text()))<1e-8
  pg.locator('#force').click();assert float(pg.locator('#metrics b').nth(1).inner_text())==0
  pg.locator('#I').fill('0');assert pg.locator('#metrics b').count()==0;pg.locator('#solve').click();assert pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4 and not err and all(x.startswith('file:') for x in req)
  pg.screenshot(path=str(Path(__file__).resolve().parent/f'p514-review-{w}.png'),full_page=True);pg.close();print(w,'PASS independent quadrature UI 4 cases and all rows, cancellation, zero load, invalid/stale/reset, offline SVG')
 b.close()
