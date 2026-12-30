import sys,os,math
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox','--disable-gpu','--renderer-process-limit=1'])
 for w in [320,1440]:
  ctx=browser.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri(),timeout=120000)
  for R,s,a,v,t in [(1,10,0,.5,.5),(5,170,360,1.5,.5),(5,170,180,1,0),(1,10,73,1,1),(5,90,180,.5,.75)]:
   for id,x in zip(['r','s','a','w','t'],[R,s,a,v,t]):pg.locator('#'+id).fill(str(x))
   alpha=math.radians(s/2);theta=math.radians(a);rot=np.array([[math.cos(theta),-math.sin(theta)],[math.sin(theta),math.cos(theta)]])
   P=np.array([[R*math.cos(alpha),-R*math.sin(alpha)],[R/math.cos(alpha),0],[R*math.cos(alpha),R*math.sin(alpha)]])@rot.T
   weights=np.array([1,math.cos(alpha)*v,1]);H=np.column_stack((P*weights[:,None],weights));scale=166/max(map(np.linalg.norm,P))
   pts=pg.locator('#diagram polyline').last.get_attribute('points').split();assert len(pts)==361
   for i,z in enumerate(pts):
    u=i/360;A=(1-u)*H[:-1]+u*H[1:];Q=(1-u)*A[0]+u*A[1];q=Q[:2]/Q[2]
    x,y=map(float,z.split(','));assert math.hypot(x-(210+q[0]*scale),y-(210-q[1]*scale))<1e-7
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
  pg.locator('#exact').click();assert pg.locator('#w').input_value()=='1'
  with pg.expect_download()as d:pg.locator('#download').click()
  import xml.etree.ElementTree as ET
  assert ET.parse(d.value.path()).getroot().tag=='{http://www.w3.org/2000/svg}svg'
  assert not errors and not net;print('Chrome',w,'5 actual cases all 1805 SVG points, exact/perturbed radius, bbox, valid SVG export, offline PASS')
  ctx.close()
 browser.close()
