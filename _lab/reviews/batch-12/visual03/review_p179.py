import os
from pathlib import Path
from decimal import Decimal as D,getcontext
import hashlib,random,math
from playwright.sync_api import sync_playwright
getcontext().prec=60
src=(Path(__file__).resolve().parents[4]/'p179-summing-node/index.html');dst=Path(__file__).parent
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7bed346955f401ec743b8b98992b5290e4f4942813ec5e40293d04bbd1851242'
def oracle(vals):
 v=[D(str(t)) for t in vals[:3]];r=[D(str(t)) for t in vals[3:6]];F=D(str(vals[-1]));i=[a/b for a,b in zip(v,r)];y=-sum(i)*F
 return [y,y/F,0], [[-F/b,c,-F*c] for b,c in zip(r,i)]
def cmp(a,b):assert math.isclose(float(a),float(b),rel_tol=5.1e-7,abs_tol=1e-10),(a,b)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox'])
 for width in (1440,320):
  p=b.new_page(viewport={'width':width,'height':900});req=[];err=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:req.append(r.url));p.route('http**',lambda r:r.abort());p.goto(src.as_uri())
  rng=random.Random(179);cases=[[1,-2,3,10,20,30,20],[0,0,0,.1,.1,.1,1000],[100,-100,.01,.1,.1,1000,1000],[-100,-100,-100,.1,.1,.1,1000],[1,-2,0,10,20,30,20]]+[[*[round(rng.uniform(-100,100),4) for j in range(3)],*[round(10**rng.uniform(-.9,2.9),5) for j in range(4)]] for i in range(15)]
  keys=['v1','v2','v3','r1','r2','r3','rf']
  for v in cases:
   for id,x in zip(keys,v):p.locator('#'+id).fill(str(x))
   p.locator('#solve').click();s,r=oracle(v)
   for a,z in zip(p.locator('#stats b').all_inner_texts(),s):cmp(a,z)
   for i,y in enumerate(r):
    for a,z in zip(p.locator('#result tr').nth(i).locator('td').all_inner_texts()[1:],y):cmp(a,z)
   assert p.locator('#bars rect').count()==4
  p.locator("#reset").click();p.locator("#v1").fill("10");assert not p.locator("#stats b").count() and not p.locator("#result tr").count() and "待重算" in p.locator("#status").inner_text()
  p.locator("#solve").click();assert p.locator("#result tr").count()==3
  for id,x in [('v1',''),('v2','101'),('r1','.099'),('rf','1000.01')]:
   p.locator('#reset').click();p.locator('#'+id).fill(x);p.locator('#solve').click();assert not p.locator('#result tr').count() and not p.locator('#stats b').count()
  p.locator('#cancel').click();assert float(p.locator('#stats b').first.inner_text())==0
  p.locator('#reset').click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not err and all(i.startswith('file:') for i in req)
  p.screenshot(path=str(dst/f'P179-{width}.png'),full_page=True);print(width,'PASS 20 independently computed KCL cases plus inversion contribution, invalid, zero cancellation, offline');p.close()
 b.close()
