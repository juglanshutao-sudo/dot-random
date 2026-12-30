import sys,os,math,cmath
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for x,y,n in [(0,0,32),(-100,0,32),(100,-100,1),(1e-9,0,32),(0,-100,7)]:
   for id,v in [('x',x),('y',y),('n',n)]:pg.locator('#'+id).fill(str(v));assert pg.locator('#branch').is_disabled()
   pg.locator('#solve').click();N=n if x or y else 1
   assert pg.locator('#rows tr').count()==N and pg.locator('#branch option').count()==N
   pg.locator('#branch').select_option(str(N-1));assert 'k='+str(N-1) in pg.locator('#detail').inner_text()
   circ=pg.locator('#diagram circle').evaluate_all('(xs)=>xs.slice(1).map(e=>[+e.getAttribute("cx"),+e.getAttribute("cy")])')
   assert len(circ)==N
   for k,(a,b) in enumerate(circ):
    q=cmath.exp((cmath.log(complex(x,y))+2j*math.pi*k)/n) if x or y else 0;u=q/abs(q) if q else 0
    if x or y:assert math.hypot(a-210-166*u.real,b-210+166*u.imag)<1e-8
    else:assert a==b==210
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  pg.locator('#x').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#info').inner_text() and not pg.locator('#diagram').inner_html()
  pg.locator('#unity').click();assert '不同根' in pg.locator('#info').inner_text()
  assert not errors and not net;print('Chrome',w,'zero multiplicity, n32/n1, tiny/max and negative real branch, actual SVG root circle coords/bbox/stale/offline PASS')
  ctx.close()
 browser.close()
