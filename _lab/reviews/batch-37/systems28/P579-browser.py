import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for L,C,a,q in [(.2,.2,3,0),(5,5,.2,1),(1,1,1,.5),(.7,4.1,2.3,.75),(2.3,1.7,.4,.001)]:
   for key,v in zip(['L','C','a','q'],[L,C,a,q]):pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html() and not pg.locator('#phase').inner_html()
   pg.locator('#solve').click();K=q*math.pi/a;speed=a/math.sqrt(L*C);disp=lambda x:math.sqrt(max(0,(2-2*math.cos(x*a))/(L*C)));v=disp(K);h=min(1e-5/a,K/10) if K else 1e-5;vg=speed if q==0 else 0 if q==1 else (disp(K+h)-disp(K-h))/(2*h);exp=[v,K*speed,speed if q==0 else v/K,vg]
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),exp):assert math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-8),(x,y)
   assert pg.locator('#chart polyline').count()==2 and pg.locator('#phase polyline').count()==2
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#q').fill('1.1');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p579-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: five dispersion cases including DC/edge, all displayed metrics, stale/invalid/reset, SVG/overflow/offline')
 b.close()
