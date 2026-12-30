from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math
p=(Path(__file__).resolve().parents[4]/'p324-crank-kinematics')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':950});errs=[];req=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for r,l,d,o in [(9.9,10,90,100),(.001,.002,180,-100),(1,3,45,-5),(10,100,359,0)]:
   for i,v in zip(['r','l','theta','w'],[r,l,d,o]):q.locator('#'+i).fill(str(v))
   assert q.locator('#stats b').count()==0
   q.locator('#solve').click();actual=list(map(float,q.locator('#stats b').all_inner_texts()))
   t=math.radians(d);cx=r*math.cos(t);cy=r*math.sin(t);h=math.sqrt(l*l-cy*cy);vx=-o*cy;vy=o*cx;vh=-cy*vy/h
   expected=[cx+h,vx+vh,-o*o*cx-(vh*vh+vy*vy-cy*cy*o*o)/h]
   assert all(math.isclose(a,b,rel_tol=1e-7,abs_tol=1e-8) for a,b in zip(actual,expected)),(actual,expected)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for id in ['diagram','pos','vel','acc']:
    assert q.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#l').fill('');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#r').fill('1');q.locator('#l').fill('1');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#reset').click();assert q.locator('#stats b').count()==3
  assert not errs and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS actual offline dual width 8 cases, signed speed and stationary, geometry labels, invalid/blank/stale/reset')
