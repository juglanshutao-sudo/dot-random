import sys,os,math
from pathlib import Path
import numpy as np
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1])
def vec(a):
 lon,lat=np.radians(a);return np.array([np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)])
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [320,1440]:
  ctx=b.new_context(viewport={'width':w,'height':850},offline=True,accept_downloads=True);pg=ctx.new_page();errors=[];net=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.on('request',lambda req:net.append(req.url) if req.url.startswith(('http:','https:')) else None)
  pg.goto((p/'index.html').as_uri())
  for pl,pb,ql,qb,ya,pi in [(-179,10,179,10,180,0),(0,89,179,89,0,90),(0,0,179,0,-180,-90),(-35,20,72,50,15,25)]:
   for id,v in zip(['pl','pb','ql','qb','yaw','pitch'],[pl,pb,ql,qb,ya,pi]):pg.locator('#'+id).fill(str(v))
   assert pg.locator('svg path[stroke="#548ab0"]').count()==360 and pg.locator('svg path[stroke="#c8793e"]').count()==180
   x=vec([pl,pb]);y=vec([ql,qb]);a=math.acos(np.clip(x@y,-1,1))
   right=vec([ya+90,0]);view=vec([ya,pi]);up=np.cross(view,right)
   strokes=pg.locator('svg path[stroke="#c8793e"]').evaluate_all("(xs)=>xs.map(e=>[e.getAttribute('d'),e.hasAttribute('stroke-dasharray')])")
   for i,(d,back) in enumerate(strokes):
    p0=x*math.sin((1-i/180)*a)/math.sin(a)+y*math.sin(i/180*a)/math.sin(a);p1=x*math.sin((1-(i+1)/180)*a)/math.sin(a)+y*math.sin((i+1)/180*a)/math.sin(a)
    z=d.replace('M','').replace(' L',',').split(',');coords=list(map(float,z))
    expected=[240+195*(p0@right),240-195*(p0@up),240+195*(p1@right),240-195*(p1@up)]
    assert max(abs(v-w) for v,w in zip(coords,expected))<1e-7
    depth=(p0+p1)@view
    if abs(depth)>1e-9:assert back==(depth<0)
   assert pg.evaluate('document.documentElement.scrollWidth')<=w
   assert pg.evaluate("""()=>[...document.querySelectorAll('svg text')].every(e=>{let z=e.getBBox(),v=e.ownerSVGElement.viewBox.baseVal;return z.x>=-1&&z.y>=-1&&z.x+z.width<=v.width+1&&z.y+z.height<=v.height+1})""")
  for id,v in zip(['pl','pb','ql','qb'],[0,0,180,0]):pg.locator('#'+id).fill(str(v))
  assert '对跖' in pg.locator('#info').inner_text() and pg.locator('#download').is_disabled()
  pg.locator('#reset').click();pg.locator('#face').click()
  with pg.expect_download() as d:pg.locator('#download').click()
  import xml.etree.ElementTree as ET
  assert ET.parse(d.value.path()).getroot().tag=='{http://www.w3.org/2000/svg}svg'
  assert not errors and not net;print('Chrome',w,'4 actual configurations all 720 shorter arc segments, occlusion/bbox, antipodal clears, SVG valid, offline PASS')
  ctx.close()
 b.close()
