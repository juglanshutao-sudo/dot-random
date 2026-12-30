import sys,os,math,re
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for a,r,t in [(a,r,t)for a in [1,5]for r in [.1,.62,1]for t in [0,89,90,180,270,360]]:
   for id,v in [('a',a),('r',r),('t',t)]:pg.locator('#'+id).fill(str(v))
   b=a*r;c=math.sqrt(max(0,a*a-b*b));u=math.radians(t);P=np.array([a*math.cos(u),b*math.sin(u)]);F=np.array([-c,0]);tau=np.array([-a*math.sin(u),b*math.cos(u)]);tau/=np.linalg.norm(tau);mirror=P+2*tau*np.dot(F-P,tau)-(F-P)
   vals=[float(v)for v in re.findall(r'(?:M|L)([-\d.e+]+),([-\d.e+]+)',pg.locator('svg path[stroke="#a18cb7"]').get_attribute('d'))[1]]
   assert math.hypot(vals[0]-(300+mirror[0]*75/a),vals[1]-(210-mirror[1]*75/a))<1e-7
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#circle').click();assert pg.locator('#r').input_value()=='1'
  pg.locator('#reset').click()
  with pg.expect_download() as d:pg.locator('#download').click()
  import xml.etree.ElementTree as ET
  assert ET.parse(d.value.path()).getroot().tag=='{http://www.w3.org/2000/svg}svg'
  assert not errors and not net;print('Chrome',w,'36 actual extreme shapes, mirror coordinates, bbox, circle/reset, valid SVG, offline PASS')
  ctx.close()
 browser.close()
