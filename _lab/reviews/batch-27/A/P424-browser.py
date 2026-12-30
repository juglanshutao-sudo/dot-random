import sys,os,re,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  def setrange(id,x):pg.locator('#'+id).fill(str(x))
  for t,a,b in [(0,0,0),(180,25,0),(179,270,.1),(90,180,-.1),(45,360,1)]:
   for id,x in [('theta',t),('az',a),('b',b)]:setrange(id,x)
   s=pg.locator('#info').inner_text()
   if t==180:assert '无有限像' in s and pg.locator('#plane circle').count()==1
   else:
    q=math.tan(math.radians(t)/2);a=math.radians(a)
    vals=[float(x) for x in re.search(r'Q=\(([^)]+)\)',s).group(1).split(',')]
    for x,y in zip(vals,[q*math.cos(a),q*math.sin(a)]):assert math.isclose(x,y,abs_tol=1e-7,rel_tol=1e-8)
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#mode').select_option('inverse')
  for u,v,b in [(-10,10,-1),(10,-10,1),(0,0,0),(0.1,0.2,.1)]:
   for id,x in [('u',u),('v',v),('b',b)]:setrange(id,x)
   s=pg.locator('#info').inner_text();xyz=[float(x) for x in re.search(r'P=\(([^)]+)\)',s).group(1).split(',')]
   expected=(2*u/(1+u*u+v*v),2*v/(1+u*u+v*v),(u*u+v*v-1)/(1+u*u+v*v))
   assert all(math.isclose(x,y,rel_tol=1e-8,abs_tol=1e-8) for x,y in zip(xyz,expected))
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  assert not errors and not net;print('Chrome',w,'south/north and near-north, signed quadrants, inverse ranges ±10 and circle/line, no overflow/offline PASS');ctx.close()
 browser.close()
