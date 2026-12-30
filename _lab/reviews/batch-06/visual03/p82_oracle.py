import os
import math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p82-cam-motion/index.html')
def pos(c,t):
 h,rise,high,fall=[c[k] for k in ['h','rise','high','fall']]
 t=t%360
 def F(u):return u-math.sin(math.tau*u)/math.tau if c['mode']=='cycloid' else math.sin(math.pi*u/2)**2
 if t<rise:return h*F(t/rise)
 if t<rise+high:return h
 if t<rise+high+fall:return h*(1-F((t-rise-high)/fall))
 return 0
def numerical(c,t):
 dt=.0005
 s=pos(c,t)
 d=(pos(c,t+dt)-pos(c,t-dt))/(2*dt)
 dd=(pos(c,t+dt)-2*s+pos(c,t-dt))/(dt*dt)
 return s,d*c['rpm']*6,dd*(c['rpm']*6)**2
cases=[
 (dict(base=30,h=20,rise=100,high=60,fall=120,rpm=60,mode='cycloid'),[25,50,75,130,180,230,320]),
 (dict(base=12,h=27,rise=70,high=0,fall=200,rpm=150,mode='harmonic'),[10,30,55,90,170,240,315]),
 (dict(base=150,h=100,rise=5,high=0,fall=350,rpm=600,mode='cycloid'),[1,2.5,4,15,100,250,357]),
 (dict(base=5,h=0,rise=90,high=90,fall=90,rpm=120,mode='harmonic'),[10,90,190,350]),
 (dict(base=24,h=11,rise=85,high=70,fall=205,rpm=0,mode='harmonic'),[20,90,180,359.5]),
]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for c,times in cases:
  for k,v in c.items():
   if k=='mode':g.locator('#mode').select_option(v)
   else:g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0 and g.locator('#angle').is_disabled()
  g.locator('#solve').click();assert g.locator('#stats b').count()==4
  for t in times:
   g.locator('#angle').fill(str(t));got=list(map(float,g.locator('#stats b').all_inner_texts()[1:]));want=numerical(c,t)
   # derivative via finite differences, canceling at extremal points
   assert math.isclose(got[0],want[0],rel_tol=1e-4,abs_tol=1e-6)
   assert math.isclose(got[1],want[1],rel_tol=2e-4,abs_tol=.01)
   assert math.isclose(got[2],want[2],rel_tol=2e-3,abs_tol=1.0),(c,t,got,want)
   pts=g.locator('#cam polygon').get_attribute('points').split();x,y=map(float,pts[round(t*2)].split(','))
   scale=135/(c['base']+c['h']);assert abs(x-350)<1e-7 and abs(y-(218-scale*(c['base']+want[0])))<1e-7
   assert g.evaluate("Array.from(document.querySelectorAll('#disp text,#velocity text,#accel text')).every(e=>{let b=e.getBBox();return b.x>=0&&b.x+b.width<=700})")
   print(c['mode'],t,got,want,'rotated contact',x,y)
  g.locator('#angle').fill('0');first=g.locator('#stats b').all_inner_texts();g.locator('#angle').fill('360');assert first==g.locator('#stats b').all_inner_texts()
 # harmonic stage boundaries, zero high rest -> immediate return at rise angle
 for k,v in dict(base=30,h=20,rise=100,high=0,fall=120,rpm=60).items():g.locator('#'+k).fill(str(v))
 g.locator('#mode').select_option('harmonic');g.locator('#solve').click();g.locator('#angle').fill('100');a=g.locator('#stats b').all_inner_texts();assert a[0]=='回程' and float(a[1])==20 and float(a[2])==0 and float(a[3])<0
 g.locator('#high').fill('150');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#high').fill('0');g.locator('#h').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#h').fill('20');g.locator('#solve').click();g.screenshot(path=str(Path(__file__).with_name('P82-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P82-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
