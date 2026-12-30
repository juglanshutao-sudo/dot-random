import sys,os,math,re
from pathlib import Path
from scipy.special import fresnel
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def exact(s,a):
 if a==0:return s,0.
 sy,cx=fresnel(s*math.sqrt(abs(a)/math.pi));f=math.sqrt(math.pi/abs(a));return f*cx,f*sy*(1 if a>0 else -1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for a,L,t in [(a,L,t) for a in [-4,-.1,0,2.3,4] for L,t in [(0,0),(.88,47),(2,100),(2,82)]]:
   for id,v in [('a',a),('l',L),('t',t)]:pg.locator('#'+id).fill(str(v))
   s=L*t/100;x,y=exact(s,a)
   z=pg.locator('svg circle').last;cx=float(z.get_attribute('cx'));cy=float(z.get_attribute('cy'))
   assert abs(cx-(150+90*x))<1e-6 and abs(cy-(210-90*y))<1e-6
   points=pg.locator('svg polyline').get_attribute('points').split();assert len(points)==121
   for i,point in enumerate(points):
    aa,bb=map(float,point.split(','));x,y=exact(L*i/120,a);assert math.hypot(aa-150-90*x,bb-210+90*y)<1e-6
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#zero').click();assert 'κ=0' in pg.locator('#info').inner_text()
  with pg.expect_download() as d:pg.locator('#download').click()
  import xml.etree.ElementTree as ET
  svg=ET.parse(d.value.path());assert svg.getroot().tag=='{http://www.w3.org/2000/svg}svg'
  assert not errors and not net;print('Chrome',w,20,'actual configurations, all 2420 rendered Fresnel points, marker, bbox, standalone SVG, zero/reset, offline PASS')
  ctx.close()
 b.close()
