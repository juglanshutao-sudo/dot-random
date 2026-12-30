from pathlib import Path
from playwright.sync_api import sync_playwright
from fractions import Fraction as F
import os,math
p=(Path(__file__).resolve().parents[4]/'p388-cart-collision')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':900});errs=[];req=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for vals in [(2,3,5,-1,.7),(1000,.001,100,-100,0),(1,2,-1,5,1),(1,1,1e-9,-1e-9,1),(2,3,0,0,0)]:
   for i,v in zip(['m1','m2','u1','u2','e'],vals):q.locator('#'+i).fill(str(v))
   assert q.locator('#stats b').count()==0
   q.locator('#solve').click();m,n,u,v,e=map(lambda x:F(str(x)),vals);cm=(m*u+n*v)/(m+n)
   x,y=(cm-e*(u-cm),cm-e*(v-cm)) if u>v else (u,v)
   loss=(m*u*u+n*v*v-m*x*x-n*y*y)/2
   for got,ref in zip(map(float,q.locator('#stats b').all_inner_texts()),[x,y,loss]):assert math.isclose(got,float(ref),rel_tol=1e-7,abs_tol=1e-12),(got,ref)
   assert ('无碰撞' in q.locator('#status').inner_text())==(u<=v)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert q.locator('#diagram text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#e').fill('2');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#reset').click();assert q.locator('#stats b').count()==3
  assert not errs and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS real locked offline Chrome two widths ×5: extrema, inelastic/elastic/no collision, minimum nonzero, stale invalid reset, SVG bounds')
