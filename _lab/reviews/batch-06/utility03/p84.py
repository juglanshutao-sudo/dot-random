from pathlib import Path
import os,math,hashlib
from playwright.sync_api import sync_playwright
root=(Path(__file__).resolve().parents[4]/'p84-mohr-circle')
print('SHA',hashlib.sha256((root/'index.html').read_bytes()).hexdigest())
def near(x,y,eps=1e-7):assert math.isclose(x,y,rel_tol=1e-10,abs_tol=eps),(x,y)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox']);pg=b.new_page(viewport={'width':1440,'height':900});errs=[];req=[]
 pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:req.append(r.url));pg.goto((root/'index.html').as_uri())
 for sx,sy,tau in [(80,20,40),(10,90,-21),(-70,-20,25),(0,0,-1000),(1000,-1000,1000),(50,50,0),(-1000,-1000,0),(0,0,0),(.00001,-.00003,.00004)]:
  for k,v in [('sx',sx),('sy',sy),('tau',tau)]:pg.locator('#'+k).fill(str(v))
  pg.locator('#solve').click()
  for deg in [-180,-131,-45,0,25,90,179,180]:
   r=pg.evaluate('([sx,sy,tau,deg])=>{let d=M.solve({sx,sy,tau});return {...d,rot:d.at(deg)}}',[sx,sy,tau,deg])
   # independent bilinear forms e'·Sigma·e': rotate basis and calculate matrix product
   c=math.cos(math.radians(deg));s=math.sin(math.radians(deg));ex=(c,s);ey=(-s,c)
   def form(a,b):return a[0]*(sx*b[0]+tau*b[1])+a[1]*(tau*b[0]+sy*b[1])
   v=r['rot'];near(v['sx'],form(ex,ex));near(v['sy'],form(ey,ey));near(v['tau'],form(ex,ey));near(v['det'],sx*sy-tau*tau,1e-6)
   near(r['s1']+r['s2'],sx+sy);near(r['s1']*r['s2'],sx*sy-tau*tau,1e-6)
   near(r['tau3D'],(max(r['s1'],0)-min(r['s2'],0))/2)
  if r['R']:
   pg.locator('#principal').click();near(float(pg.locator('#stats b').last.inner_text()),0,1e-7)
   pg.locator('#maxShear').click();near(float(pg.locator('#stats b').last.inner_text()),r['R'],max(1e-7,r['R']*5e-6))
  else:assert pg.locator('#principal').is_disabled() and pg.locator('#maxShear').is_disabled()
  print('PASS tensor',sx,sy,tau)
 pg.locator('#sx').fill('1001');assert pg.locator('#angle').is_disabled();pg.locator('#solve').click();assert '超界' in pg.locator('#status').inner_text()
 pg.get_by_role('button',name='默认',exact=True).click()
 pg.locator('#angleNum').fill('181');pg.locator('#angleNum').press('Tab');assert '180°' in pg.locator('#status').inner_text()
 for width in [320,1440]:
  pg.set_viewport_size({'width':width,'height':900});assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,pg.evaluate('document.documentElement.scrollWidth'))
 assert not errs,errs;assert all(u.startswith(('file:','blob:','data:')) for u in req),req
 print('PASS 72 tensor rotations, principal and positive shear controls, invalid, 320/1440 and offline');b.close()
