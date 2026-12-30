import math,cmath,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p147-transformer-phasor/index.html')
cases=[
 dict(mode='load',N1=100,N2=50,V=100,phase=0,R=6,X=8),
 dict(mode='load',N1=50,N2=100,V=80,phase=-35,R=6,X=-8),
 dict(mode='load',N1=1000,N2=1,V=500,phase=180,R=100000,X=100000),
 dict(mode='load',N1=1,N2=1000,V=500,phase=37,R=.006,X=.008),
 dict(mode='load',N1=9,N2=7,V=200,phase=-180,R=0,X=-30),
 dict(mode='load',N1=3,N2=7,V=0,phase=90,R=20,X=40),
 dict(mode='open',N1=3,N2=8,V=120,phase=45,R='',X=''),
]
def oracle(c):
 a=c['N1']/c['N2'];v1=cmath.rect(c['V'],math.radians(c['phase']));v2=v1/a
 if c['mode']=='open':z=zin=None;i1=i2=0j
 else:
  z=complex(c['R'],c['X']);zin=z*a*a;i1=v1/zin;i2=i1*a
 return a,[v1,v2,i1,i2,z,zin],v1*i1.conjugate(),v2*i2.conjugate()
with sync_playwright() as s:
 b=s.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for c in cases:
  # set load first to permit editing; open should ignore empties
  g.locator('#mode').select_option('load')
  for k,v in c.items():
   if k!='mode':g.locator('#'+k).fill(str(v))
  g.locator('#mode').select_option(c['mode']);assert g.locator('#stats b').count()==0
  g.locator('#solve').click();assert g.locator('#circuit path[marker-end]').count()==2;assert g.evaluate("Array.from(document.querySelectorAll('#circuit path[marker-end]')).every(e=>e.getPointAtLength(e.getTotalLength()).x>e.getPointAtLength(0).x&&e.getTotalLength()===55)");a,vals,S1,S2=oracle(c);got=list(map(float,g.locator('#stats b').all_inner_texts()));target=[a,abs(vals[1]),abs(vals[2]),abs(vals[3])];print(c,got,target)
  assert len(got)==4 and all(math.isclose(x,y,rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(got,target))
  for j,v in enumerate(vals):
   z=g.locator('#result tr').nth(j).locator('td').all_inner_texts()[1:];print(j,z,v)
   if v is None:assert '∞' in z[0]
   else:
    # Near-cancelled pure real or imaginary components may carry roundoff; scale tolerance to magnitude.
    assert all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=max(1e-8,abs(v)*1e-12)) for x,y in zip(z[:3],[v.real,v.imag,abs(v)]))
    if abs(v)==0:assert z[3]=='未定义'
    else:assert abs((float(z[3])-math.degrees(cmath.phase(v))+180)%360-180)<.002
  check=list(map(float,g.locator('#checks b').all_inner_texts()));ref=[S1.real,S1.imag,S2.real,S2.imag];assert all(math.isclose(x,y,rel_tol=8e-6,abs_tol=max(1e-8,abs(S1)*1e-12)) for x,y in zip(check[:4],ref));assert check[4]<max(1e-8,abs(S1)*1e-12);assert check[5]<max(1e-8,abs(vals[2])*1e-12)
 g.locator('#mode').select_option('load');g.locator('#R').fill('0');g.locator('#X').fill('0');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="cap"]').click();g.locator('#N1').fill('1.5');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="cap"]').click();g.screenshot(path=str(Path(__file__).with_name('P147-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P147-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
