import os
import math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p115-loop-field/index.html')
def numeric(R,I,N,z,z0):
 R,z,z0=R/100,z/100,z0/100
 # midpoint quadrature of full vector dl × r / |r|^3 around loop.
 s=[0.,0.,0.];m=720;dt=math.tau/m
 for j in range(m):
  t=(j+.5)*dt;x=R*math.cos(t);y=R*math.sin(t);dl=(-R*math.sin(t)*dt,R*math.cos(t)*dt,0.);r=(-x,-y,z-z0);r3=math.sqrt(sum(v*v for v in r))**3
  c=[dl[1]*r[2]-dl[2]*r[1],dl[2]*r[0]-dl[0]*r[2],dl[0]*r[1]-dl[1]*r[0]]
  for k in range(3):s[k]+=.1*I*N*c[k]/r3
 assert math.hypot(s[0],s[1])<1e-7*max(abs(s[2]),1)
 return s[2]
cases=[
 dict(mode='single',R1=10,I1=2,N1=1,R2=10,I2=2,N2=1,d=10,span=30),
 dict(mode='single',R1=1,I1=-10,N1=100,R2=50,I2=0,N2=1,d=100,span=200),
 dict(mode='double',R1=10,I1=2,N1=1,R2=10,I2=2,N2=1,d=10,span=10),
 dict(mode='double',R1=10,I1=2,N1=1,R2=10,I2=-2,N2=1,d=10,span=30),
 dict(mode='double',R1=10,I1=2,N1=1,R2=10,I2=2,N2=1,d=0,span=1),
 dict(mode='double',R1=1,I1=10,N1=100,R2=50,I2=-.5,N2=13,d=100,span=200),
 dict(mode='double',R1=5,I1=0,N1=1,R2=20,I2=0,N2=12,d=3,span=20),
]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':920});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for c in cases:
  for k,v in c.items():
   if k=='mode':g.locator('#mode').select_option(v)
   else:g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0 and g.locator('#pos').is_disabled();g.locator('#solve').click()
  def fields(z):
   b1=numeric(c['R1'],c['I1'],c['N1'],z,0 if c['mode']=='single' else -c['d']/2);b2=0 if c['mode']=='single' else numeric(c['R2'],c['I2'],c['N2'],z,c['d']/2)
   return b1,b2,b1+b2
  center=fields(0)[2]
  for k in [0,53,150,200,250,400]:
   g.locator('#pos').fill(str(k));z=(k/200-1)*c['span'];want=[z,*fields(z)];stats=g.locator('#stats b').all_inner_texts();check=list(map(float,g.locator('#checks b').all_inner_texts()));print(c['mode'],k,stats,want,check)
   assert all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=1e-7) for x,y in zip(stats[:4],want))
   if abs(want[-1])<1e-10:assert stats[-1]=='零场'
   else:assert stats[-1]==('+z' if want[-1]>0 else '−z')
   assert math.isclose(check[0],center,rel_tol=8e-6,abs_tol=1e-7) and abs(check[1])<1e-8
  assert g.locator('#profile polyline').count()==(2 if c['mode']=='single' else 3)
  assert g.evaluate("Array.from(document.querySelectorAll('#profile text')).every(e=>{let b=e.getBBox();return b.x>=0&&b.x+b.width<=700})")
 g.locator('#N1').fill('1.5');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#N1').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="opposite"]').click();g.screenshot(path=str(Path(__file__).with_name('P115-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P115-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
