import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
def close(a,b):return math.isclose(a,b,rel_tol=5.2e-5,abs_tol=1e-10)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for C,k,x,V in [(1,4,.4,1),(.2,8,0,3),(5,8,1,3),(1.2,1,.5,2),(3,4,.5,0),(.7,2.4,.25,1.7)]:
   for key,v in zip(['C','k','x','V'],[C,k,x,V]):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html() and not pg.locator('#rows').inner_html()
   pg.locator('#solve').click();cap=C*(1-x)+C*k*x;Q=C*V;u0=C*V*V/2;UQ=Q*Q/(2*cap);UV=cap*V*V/2;W=V*(cap*V-Q);FQ=(Q/cap)**2*(C*k-C)/2;FV=V*V*(C*k-C)/2
   for a,b0 in zip(pg.locator('#metrics b').all_inner_texts(),[cap,FQ,FV,W]):assert close(float(a),b0),(a,b0)
   for row,exp in zip(pg.locator('#rows tr').all(),[(UQ,UV),(Q,cap*V),(0,W),(u0-UQ,W-(UV-u0)),(FQ,FV)]):
    cells=row.locator('td').all_inner_texts()
    for a,b0 in zip(cells[1:],exp):assert close(float(a),b0),(a,b0)
   assert pg.locator('#chart polyline').count()==2
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#x').fill('1.1');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p611-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: six fixed-Q/fixed-V cases all metrics/rows, endpoints zero/neutral, stale/invalid/reset, SVG/overflow/offline')
 b.close()
