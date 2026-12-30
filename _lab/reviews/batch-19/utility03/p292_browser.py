from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math
p=(Path(__file__).resolve().parents[4]/'p292-rolling-curve')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':900});errs=[];req=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for R,r,d,o in [(1,1,0,100),(.01,0,720,100),(10,3,180,0),(10,3,720,100),(.2,.5,90,5)]:
   for i,v in zip(['R','ratio','deg','omega'],[R,r,d,o]):q.locator('#'+i).fill(str(v))
   assert q.locator('#stats b').count()==0
   q.locator('#solve').click()
   t=math.radians(d);off=R*r*complex(-math.sin(t),-math.cos(t));pos=complex(R*t,R)+off;vel=R*o-1j*o*off
   actual=list(map(float,q.locator('#stats b').all_inner_texts()))
   for v,e in zip(actual,[pos.real,pos.imag,abs(vel)]):assert math.isclose(v,e,abs_tol=1e-7,rel_tol=1e-6),(v,e)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  q.locator('#omega').fill('');q.locator('#solve').click();assert q.locator('#stats b').count()==0 and q.locator('#slider').is_disabled()
  q.locator('#normal').click();assert q.locator('#stats b').count()==0
  q.locator('#reset').click();assert q.locator('#stats b').count()==3
  q.locator('#slider').fill('360');assert float(q.locator('#stats b').nth(2).inner_text())==0
  assert not errs and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS independent actual offline Chrome 1440/320: 10 cases + stale, blank, reset, cusp and no horizontal document overflow')
