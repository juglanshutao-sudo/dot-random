import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]);assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for V,r,L,beta in [(3,.1,.2,1.6),(.2,.3,.05,1.7),(10,.05,.8,0),(1.1,.22,.43,1.2),(10,.05,.05,1.7),(2.4,.2,.5,0)]:
   for key,v in zip(['V','r','L'],[V,r,L]):pg.locator('#'+key).fill(str(v))
   pg.locator('#b').select_option(str(beta));assert pg.locator('#metrics b').count()==0 and not pg.locator('#chart').inner_html()
   pg.locator('#solve').click();S=math.pi*r*r;Le=L+beta*r;f=math.sqrt(S/(V*Le))/(2*math.pi);f0=math.sqrt(S/(V*L))/(2*math.pi);exp=[f,f0,Le,100*(1-f/f0)]
   for x,y in zip(pg.locator('#metrics b').all_inner_texts(),exp):assert math.isclose(float(x),y,rel_tol=5.2e-5,abs_tol=1e-10),(x,y)
   valid=max(V**(1/3),Le,2*r)*f<=.1 and S*Le/V<=.1;assert ('示意指标≤0.1' if valid else '集中低频近似可能不可靠') in pg.locator('#note').inner_text()
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#V').fill('0');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p626-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: six abstract resonator cases all metrics, correction/no-correction and gate, stale/invalid/reset, SVG/overflow/offline')
 b.close()
