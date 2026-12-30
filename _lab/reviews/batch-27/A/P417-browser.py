import sys,os,math
from pathlib import Path
from scipy.special import ellipk
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for r,d,N in [(1.2,90,8),(1000,0,4096),(1.2,54.735610317245346,32),(1000,90,8)]:
   for id,v in [('r',r),('deg',d),('N',N)]:pg.locator('#'+id).fill(str(v));assert not pg.locator('#stats').inner_text()
   pg.locator('#solve').click(timeout=120000)
   rho=r*math.sin(math.radians(d));A=1+r*r+2*rho;ref=2*ellipk(4*rho/A)/(math.pi*math.sqrt(A))
   assert math.isclose(float(pg.locator('#stats b').first.inner_text()),ref,rel_tol=1e-7)
   assert '已完成' in pg.locator('#status').inner_text()
   assert pg.locator('#table tr').count()==3 and pg.locator('#chart polyline').count()==3
   pts=pg.locator('#chart polyline').evaluate_all('(xs)=>xs.map(e=>e.getAttribute("points"))')
   assert all(len(a.split())==101 for a in pts)
   assert all(64.99<=float(q.split(',')[0])<=665.01 and 19.99<=float(q.split(',')[1])<=235.01 for a in pts for q in a.split())
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#N').fill('');pg.locator('#solve').click();assert '必填' in pg.locator('#status').inner_text() and not pg.locator('#chart').inner_html()
  pg.locator('#reset').click();assert pg.locator('#N').input_value()=='32'
  assert not errors and not net;print('Chrome',w,'4 near/far axis/equator/magic-angle extreme N, elliptic reference visible, all chart coordinates, blank stale reset, offline PASS');ctx.close()
 browser.close()
