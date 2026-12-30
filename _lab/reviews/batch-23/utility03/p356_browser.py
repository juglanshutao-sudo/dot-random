from pathlib import Path
from playwright.sync_api import sync_playwright
import math,os
p=(Path(__file__).resolve().parents[4]/'p356-slot-acceleration')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':950});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
  for vals in [(0,90,3,0,1,0),(100,270,-100,100,-100,-100),(2,35,3,1,1,2),(2,180,3,0,0,18),(0,0,0,0,0,0)]:
   for i,v in zip(['r','deg','w','alpha','vr','ar'],vals):q.locator('#'+i).fill(str(v))
   assert q.locator('#stats b').count()==0
   q.locator('#solve').click();r,d,o,al,v,a=vals;e=complex(math.cos(math.radians(d)),math.sin(math.radians(d)));rad=a-r*o*o;tan=r*al+2*o*v;act=list(map(float,q.locator('#stats b').all_inner_texts()))
   assert all(math.isclose(v,ref,rel_tol=1e-7,abs_tol=1e-8)for v,ref in zip(act,[rad,tan,abs(complex(rad,tan)*e)]))
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert q.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#r').fill('-1');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#reset').click();assert q.locator('#stats b').count()==3
  assert not err and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS actual offline two widths ×5 vectors, r0 Coriolis, cancellation, signed extrema, zero diagram, stale invalid reset')
