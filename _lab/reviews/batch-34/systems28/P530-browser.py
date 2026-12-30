import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]); assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for E,eta,q,mode in [(1,200,5,'creep'),(100,1,0,'creep'),(37,13,.05,'relax'),(3,21,0,'relax'),(12,48,1.5,'creep')]:
   pg.locator('#E').fill(str(E));pg.locator('#eta').fill(str(eta));pg.locator('#q').fill(str(q));pg.locator('#mode').select_option(mode)
   assert pg.locator('#metrics b').count()==0 and pg.locator('#chart').inner_html()==''
   pg.locator('#solve').click();vals=pg.locator('#metrics b').all_inner_texts(); t=eta*q/E
   exp=[eta/E,t,.01*(1+q),.01*(1-math.exp(-q))] if mode=='creep' else [eta/E,t,.01*E*math.exp(-q),None if q==0 else .01*E]
   for a,v in zip(vals,exp):
    if v is None: assert a=='冲量点'
    else: assert math.isclose(float(a),v,rel_tol=5.2e-5,abs_tol=1e-10),(a,v)
   assert pg.locator('#chart polyline').count()==2
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#q').fill('6');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p530-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: 5 independent result paths, impulse, stale/invalid/reset, offline/overflow/SVG')
 b.close()
