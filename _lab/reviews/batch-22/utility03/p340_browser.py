from fractions import Fraction as F
from pathlib import Path
from playwright.sync_api import sync_playwright
import os,math
p=(Path(__file__).resolve().parents[4]/'p340-double-lens')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':950});errs=[];req=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda r:req.append(r.url));q.goto((p/'index.html').as_uri())
  for vals in [(10,15,5,30),(.1,.2,.3,1),(.1,.2,.30000000000000004,1),(-.01,.01,1000,.01),(10,15,0,6)]:
   for i,v in zip(['f1','f2','d','s'],vals):q.locator('#'+i).fill(str(v))
   assert q.locator('#stats b').count()==0
   q.locator('#solve').click();a=q.locator('#stats b').all_inner_texts();f1,f2,d,x=map(lambda v:F(str(v)),vals);A=1-d/f1;C=-1/f1-A/f2;D=1-d/f2;Bs=A*x+d;Ds=C*x+D;refs=[None if C==0 else -A/C,None if Ds==0 else -Bs/Ds,None if Ds==0 else 1/Ds]
   for v,e in zip(a,refs):assert ('∞' in v or '无有限' in v) if e is None else math.isclose(float(v),float(e),rel_tol=1e-7,abs_tol=1e-8),(v,e)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for id in ['parallel','object']:assert q.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#f1').fill('0');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#f1').fill('');q.locator('#solve').click();assert q.locator('#stats b').count()==0
  q.locator('#reset').click();assert q.locator('#stats b').count()==3
  assert not errs and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS actual offline 1440/320 × 5 cases, exact near degenerate, finite/infinite focus, labels, signed f, invalid/blank/reset')
