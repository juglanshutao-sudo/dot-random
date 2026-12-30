import os
import math,hashlib
from pathlib import Path
from decimal import Decimal,localcontext
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p83-buck-theory/index.html')
def oracle(c):
 with localcontext() as ctx:
  ctx.prec=50
  Vin,D,L,f,R=map(lambda x:Decimal(str(x)),[c[k] for k in ['Vin','D','L','f','R']]);L*=Decimal('1e-6');f*=1000;T=1/f
  # integral of inductor voltage over a cycle =0, current triangle area / T = load average.
  vout=(Vin*T*D)/T; di=(Vin-vout)*T*D/L; avg=vout/R; mn=avg-di/2;mx=avg+di/2;rcrit=(2*L*f)/(1-D)
  mode='BCM' if abs(mn)<Decimal('1e-30') else 'DCM' if mn<0 else 'CCM'
  return mode,[float(x) for x in [avg,mn,mx,T*D*1e6 if False else T*D*1000000,T*(1-D)*1000000,rcrit,0]],float(vout),float(di)
cases=[
 dict(Vin=24,D=.5,L=100,f=100,R=12),
 dict(Vin=24,D=.5,L=100,f=100,R=40),
 dict(Vin=24,D=.5,L=100,f=100,R=80),
 dict(Vin=12,D=.2,L=17,f=80,R=3.4), # exact boundary 2*17e-6*80e3/.8=3.4
 dict(Vin=12,D=.2,L=17,f=80,R=3.4000001),
 dict(Vin=100,D=.01,L=1,f=1,R=.1),
 dict(Vin=1,D=.99,L=10000,f=1000,R=10000),
]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for c in cases:
  for k,v in c.items():g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0 and g.locator('#phase').is_disabled()
  g.locator('#solve').click();mode,table,vo,di=oracle(c);stat=g.locator('#status').inner_text();actual=list(map(float,g.locator('#result tr td:last-child').all_inner_texts()));print(c,mode,actual,table,stat)
  assert len(actual)==7 and all(math.isclose(x,y,rel_tol=6e-6,abs_tol=1e-10) for x,y in zip(actual,table))
  if mode=='DCM':assert '实际DCM未求解' in stat and g.locator('#phase').is_disabled() and g.locator('#switchV polyline').count()==0
  else:
   assert mode in stat and g.locator('#phase').is_enabled()
   for k in [0,max(0,round(c['D']*1000)-1),round(c['D']*1000),min(1000,round(c['D']*1000)+1),1000]:
    g.locator('#phase').fill(str(k));phase=k/1000%1;val=g.locator('#stats b').all_inner_texts();mn,mx=table[1:3];on=phase<c['D'];i=mn+di*phase/c['D'] if phase<=c['D'] else mx-di*(phase-c['D'])/(1-c['D'])
    assert val[3]==('ON' if on else 'OFF') and all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=1e-10) for x,y in zip(val[:3],[vo,di,i]))
    assert g.locator('#indV polyline').count()==1
   assert g.evaluate("Array.from(document.querySelectorAll('#switchV text,#indV text,#indI text')).every(e=>{let b=e.getBBox();return b.x>=0&&b.x+b.width<=700})")
 g.locator('#R').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-R="12"]').click();g.screenshot(path=str(Path(__file__).with_name('P83-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P83-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
