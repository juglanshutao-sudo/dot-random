import os,sys,math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
d=Path(sys.argv[1]); assert hashlib.sha256((d/'index.html').read_bytes()).hexdigest()==sys.argv[2]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in (1440,320):
  pg=b.new_page(viewport={'width':w,'height':900},offline=True);errors=[];req=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((d/'index.html').as_uri())
  for L,m,M,p in [(2,5,0,0),(.2,.2,5,1),(1,1,0,.5),(1.5,2,3,.2),(1.5,2,3,.9)]:
   for key,val in zip(['L','m','M','p'],[L,m,M,p]):pg.locator('#'+key).fill(str(val))
   assert pg.locator('#metrics b').count()==0 and pg.locator('#chart').inner_html()=='' and pg.locator('#curve').inner_html()==''
   pg.locator('#solve').click();vals=pg.locator('#metrics b').all_inner_texts();c=L*(m/2+M)/(m+M);I=L**2*(m*(p*p-p+1/3)+M*(1-p)**2);dist=abs(p*L-c);ell=I/((m+M)*dist) if dist>1e-12*L else None;exp=[c,I,ell,2*math.pi*math.sqrt(ell/9.81) if ell is not None else None]
   for a,v in zip(vals,exp):
    if v is None: assert a=='无周期'
    else: assert math.isclose(float(a),v,rel_tol=5.2e-5,abs_tol=1e-10),(a,v)
   assert pg.locator('#curve path').count()==2
   assert pg.locator('svg text').evaluate_all('(a)=>a.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=v.x&&b.y>=v.y&&b.x+b.width<=v.x+v.width&&b.y+b.height<=v.y+v.height})')
  pg.locator('#p').fill('1.2');pg.locator('#solve').click();assert '超范围' in pg.locator('#status').inner_text() and pg.locator('#metrics b').count()==0
  pg.locator('#reset').click();assert pg.locator('#metrics b').count()==4
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors and all(x.startswith('file:') for x in req)
  pg.screenshot(path=f'p531-review-{w}.png',full_page=True);pg.close();print(f'{w} PASS: 5 independent result paths, center/reverse orientation, stale/invalid/reset, offline/overflow/SVG')
 b.close()
