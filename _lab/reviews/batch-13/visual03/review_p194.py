import os
from decimal import Decimal as D,getcontext
from pathlib import Path
import hashlib,math,random
from playwright.sync_api import sync_playwright
getcontext().prec=70
src=(Path(__file__).resolve().parents[4]/'p194-wrap-friction/index.html');dst=Path(__file__).parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='4cea42bc8a130477e65dcf9c9c41b558f131e97f0f0b612cd60feb4979864041'
pi=D('3.1415926535897932384626433832795028841971693993751058209749445923')
def oracle(vals):
 A,B,mu,deg=map(lambda v:D(str(v)),vals);lo,hi=sorted([A,B]);ratio=(mu*deg*pi/180).exp();return [hi/lo,ratio,lo*ratio],hi.ln()-lo.ln()<=mu*deg*pi/180
def close(a,z):assert math.isclose(float(a),float(z),rel_tol=5.1e-7,abs_tol=1e-10),(a,z)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});err=[];req=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(194);cases=[[10,20,.3,180],[.1,10000,1,360],[10,10,0,360],[1,2,0,360],[10,11,1,0],[20,10,.3,180],[100,100,1,360],[.1,.1,0,0]]+[[round(10**rng.uniform(-.9,3.9),5),round(10**rng.uniform(-.9,3.9),5),round(rng.random(),5),round(rng.uniform(0,360),5)] for i in range(12)]
  for v in cases:
   for id,x in zip(['A','B','mu','deg'],v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();values,feasible=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),values):close(a,z)
   assert ('约束满足' in p.locator('#status').inner_text())==feasible
   assert p.locator('#diagram polyline').count()==1 and p.locator('#curve polyline').count()==1
  # equality / immediately separated physical cap relative to rounding tolerance
  for factor,expect in [(1,True),(1+1e-11,False),(1-1e-11,True)]:
   for id,x in zip(['A','B','mu','deg'],[10,10*math.exp(.25*math.pi)*factor,.25,180]):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();assert ('约束满足' in p.locator('#status').inner_text())==expect
  p.locator('#reset').click();p.locator('#reverse').click();assert p.locator('#A').input_value()=='20' and 'A端' in p.locator('#direction').inner_text()
  p.locator('#A').fill('5');assert not p.locator('#stats b').count() and '待重算' in p.locator('#status').inner_text()
  for id,x in [('A',''),('B','0.09'),('mu','1.0001'),('deg','360.1')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#stats b').count()
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req);p.screenshot(path=str(dst/f'P194-{width}.png'),full_page=True);print(width,'PASS 20 independent Decimal exponential/log comparisons, cap ±1e−11, reverse, stale input and offline')
 b.close()
