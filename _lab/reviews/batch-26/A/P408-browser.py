import sys,os,math,cmath
from pathlib import Path
from fractions import Fraction
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for a,b,f in [(1,1,1000),(12,11,1000),(11,12,1000),(9,3,1000),(5,3,370),(1,12,0)]:
   pg.locator('#p').select_option(str(a));pg.locator('#q').select_option(str(b));pg.locator('#progress').fill(str(f))
   q=Fraction(a,b);P,Q=q.numerator,q.denominator;m=2*Q//math.gcd(Q+P,Q-P)
   assert f'约分 {P}/{Q} · 周期 {m}π'in pg.locator('#info').inner_text()
   points=pg.locator('#plot polyline').get_attribute('points').split()
   for j,z in enumerate(points):
    theta=m*math.pi*(f/1000)*j/(len(points)-1);v=(cmath.exp(1j*(1+float(q))*theta)+cmath.exp(1j*(1-float(q))*theta))/2
    x,y=map(float,z.split(','));assert math.hypot(x-(200+174*v.real),y-(200-174*v.imag))<8e-5
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  with pg.expect_download()as d:pg.locator('#save').click()
  import xml.etree.ElementTree as ET
  assert ET.parse(d.value.path()).getroot().tag=='{http://www.w3.org/2000/svg}svg'
  assert not errors and not net;print('Chrome',w,'6 actual period/tip/partial/zero and max inputs, every SVG trace point, actual SVG XML, offline PASS')
  ctx.close()
 browser.close()
