import os,sys,math,hashlib,cmath
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for A,G,p0,f in [(10,100,.1,0),(10000,1,10,10000),(100,10,1,11),(10,1,.1,10000),(1750,36,4.2,345)]:
   for key,v in [('A',A),('G',G),('p',p0),('f',f)]:pg.locator('#'+key).fill(str(v))
   assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html()
   pg.locator('#solve').click();vals=pg.locator('#metrics b').all_inner_texts()
   def H(freq):
    op=A/(1+1j*freq/p0);return op/(1+op/G)
   h0=abs(H(0));l,h=0,1e6
   for _ in range(70):
    mid=(l+h)/2
    if abs(H(mid))>h0/math.sqrt(2):l=mid
    else:h=mid
   fc=(l+h)/2;exp=[h0,fc,abs(H(f)),math.degrees(cmath.phase(H(f)))]
   for x,y in zip(vals,exp):assert math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-9),(x,y)
   assert pg.locator('#chart polyline').count()==2 and pg.locator('#chart circle').count()==1
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#f').fill('10001');pg.locator('#solve').click();assert '10000' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p547-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: 5 complex transfer cases, f=0 and cutoff, stale/invalid/reset, SVG bounds, offline')
 b.close()
