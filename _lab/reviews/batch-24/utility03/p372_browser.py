from pathlib import Path
from playwright.sync_api import sync_playwright
import math,os
p=(Path(__file__).resolve().parents[4]/'p372-roll-incline')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(offline=True,viewport={'width':w,'height':950});err=[];req=[];q.on('request',lambda r:req.append(r.url));q.on('pageerror',lambda e:err.append(str(e)));q.goto((p/'index.html').as_uri())
  for vals in [(0,0,.001,.001,0),(45,.5,1,.1,2),(45,.49999999999999994,1,.1,2),(89,100,1000,10,100),(30,.1,1,.5,3)]:
   for i,v in zip(['deg','mu','m','R','s'],vals):q.locator('#'+i).fill(str(v))
   assert q.locator('#table tr').count()==0
   q.locator('#solve').click();d,mu,m,R,s=vals;q0=math.radians(d)
   for nr,k in enumerate([.4,.5,1]):
    cells=q.locator('#table tr').nth(nr).locator('td').all_inner_texts();acc=9.81*math.sin(q0)/(1+k);req0=k/(1+k)*math.tan(q0);f=m*k*acc;v=math.sqrt(2*acc*s)
    for a,e in zip(map(float,cells[2:6]),[acc,req0,f,v]):assert math.isclose(a,e,rel_tol=1e-7,abs_tol=1e-8),(a,e)
    if d==45 and k==1:assert (cells[-1]=='满足')==(mu>=.5)
    elif abs(mu-req0)>1e-12:assert (cells[-1]=='满足')==(mu>=req0)
   assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
   for id in ['diagram','energy']:assert q.locator('#'+id+' text').evaluate_all('(xs)=>xs.every(x=>{let b=x.getBBox(),v=x.ownerSVGElement.viewBox.baseVal;return b.x>=0&&b.x+b.width<=v.width&&b.y>=0&&b.y+b.height<=v.height})')
  q.locator('#deg').fill('90');q.locator('#solve').click();assert q.locator('#table tr').count()==0
  q.locator('#reset').click();assert q.locator('#table tr').count()==3
  assert not err and all(x.startswith('file:') for x in req);q.close()
 b.close()
print('PASS true offline dual widths ×5 inputs, exact 45-degree threshold and next float below, energy/forces, stale/invalid reset and geometry bounds')
