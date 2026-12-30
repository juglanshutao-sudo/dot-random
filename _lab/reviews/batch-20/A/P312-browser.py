import sys,os,math
from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True)
  pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for x,y,u,v in [(-95,0,95,0),(95,30,95,31),(70,71,71,70),(-91,-40,90,40),(1,1,1,2),(-35,-20,52,40)]:
   for id,val in zip(['px','py','qx','qy'],[x,y,u,v]):pg.locator('#'+id).fill(str(val))
   z=complex(x/100,y/100);q=complex(u/100,v/100);m=(q-z)/(1-z.conjugate()*q);rho=abs(m)
   for i,(num,start,step) in enumerate([(401,-1,2/400),(161,0,rho/160)]):
    pts=pg.locator('svg polyline').nth(i).get_attribute('points').split();assert len(pts)==num
    for j,pt in enumerate(pts):
     a,c=map(float,pt.split(','));s=(start+step*j)*m/rho;r=(s+z)/(1+z.conjugate()*s)
     assert math.hypot(a-(240+200*r.real), c-(240-200*r.imag))<1e-8
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  for id,val in zip(['px','py','qx','qy'],[95,95,0,0]):pg.locator('#'+id).fill(str(val))
  assert pg.locator('#download').is_disabled() and not pg.locator('svg polyline').count()
  pg.locator('#diam').click();assert '直径' in pg.locator('#info').inner_text()
  pg.locator('#reset').click()
  with pg.expect_download() as d:pg.locator('#download').click()
  import xml.etree.ElementTree as ET
  assert ET.parse(d.value.path()).getroot().tag=='{http://www.w3.org/2000/svg}svg'
  assert not errors and not net;print('Chrome',w,'6 actual 562-point configurations, boundary endpoints, bbox, invalid clears, standalone SVG, offline PASS')
  ctx.close()
 b.close()
