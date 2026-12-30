from pathlib import Path
import hashlib,math,random,mpmath as mp
from playwright.sync_api import sync_playwright
mp.mp.dps=70
dst=Path(__file__).parent;src=dst/'P258-v0.1.0-input.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='dcc11aaf6b99b213a3243ea6737792d8e2cf187f8ddf8fd5f7c2bba582e1691b'
def oracle(v):
 w,t,L,k,h,Tb,Ta=map(lambda z:mp.mpf(str(z)),v);w/=1000;t/=1000;L/=1000;A=w*t;P=2*(w+t);m=mp.sqrt(h*P/(k*A));z=m*L;d=Tb-Ta
 # solve steady fin ODE with sinh/cosh basis, derivative at insulated end exactly zero; MP handles huge sinh
 r=[];eta=mp.tanh(z)/z if z else mp.mpf(1)
 for s in [0,mp.mpf('.5'),1]:
  theta=d*mp.cosh(z*(1-s))/mp.cosh(z)
  q=k*A*m*d*mp.sinh(z*(1-s))/mp.cosh(z)
  r.append([Ta+theta,q])
 Q=r[0][1];return [z,eta,Q],r
def close(a,z):assert math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=1e-11),(a,z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(258);cases=[[20,2,100,200,20,80,20],[.01,.01,10000,.01,10000,1000,-100],[1000,1000,.01,10000,.000001,-100,1000],[20,2,100,200,0,80,20],[20,2,100,200,20,20,20],[20,2,100,200,20,-30,50],[1000,.01,10000,10000,10000,80,20]]+[[round(10**rng.uniform(-1.9,2.9),5),round(10**rng.uniform(-1.9,2.9),5),round(10**rng.uniform(-1.9,3.9),5),round(10**rng.uniform(-1.9,3.9),5),round(10**rng.uniform(-5,3.9),8),round(rng.uniform(-100,1000),4),round(rng.uniform(-100,1000),4)] for i in range(10)]
  for v in cases:
   for id,x in zip(['width','thickness','length','k','h','Tb','Ta'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,r=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),s):close(a,z)
   for j,z in enumerate(r):
    for a,k in zip(p.locator('#result tr').nth(j).locator('td').all_inner_texts()[1:],z):close(a,k)
   assert p.locator('#temp polyline').count()==1 and p.locator('#flux polyline').count()==1
   for id in ['diagram','temp','flux']:
    assert p.locator('#'+id+' text').evaluate_all('(a)=>a.every(e=>{let b=e.getBBox();return b.x>=-0.1&&b.x+b.width<=700.1})')
  p.locator('#zero').click();assert '无散热' in p.locator('#status').inner_text()
  p.locator('#h').fill('5');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('width',''),('thickness','.009'),('length','10001'),('h','0.0000009'),('k','0'),('Tb','1001')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P258-{width}.png'),full_page=True);print(width,'PASS 17 independent large sinh/cosh ODE cases, extrema and label boxes, stale, offline')
 b.close()
