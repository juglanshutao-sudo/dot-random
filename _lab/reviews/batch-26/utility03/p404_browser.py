from pathlib import Path
from playwright.sync_api import sync_playwright
import math,os
p=(Path(__file__).resolve().parents[4]/'p404-catenary-sag')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':900});req=[];err=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
  for L,s,wgt in [(.01,.00000001,.001),(10,2,10),(1000,2000,1e6),(1,.01,10)]:
   for k,v in zip(['L','s','w'],[L,s,wgt]):q.locator('#'+k).fill(str(v))
   assert q.locator('#stats b').count()==0
   q.locator('#solve').click();a,length,res=map(float,q.locator('#stats b').all_inner_texts());u=L/(2*a)
   assert math.isclose(2*a*math.sinh(u/2)**2,s,rel_tol=1e-7,abs_tol=1e-10)
   assert math.isclose(2*a*math.sinh(u),length,rel_tol=1e-7)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert q.locator('#chart text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#s').fill('100');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#reset').click();assert q.locator('#stats b').count()==3
  assert not err and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS real locked offline 1440/320 each four cases, shallow/deep extremes, independently evaluated sag/length, stale invalid reset and SVG bounds')
