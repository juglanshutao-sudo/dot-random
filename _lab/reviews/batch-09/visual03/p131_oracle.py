import math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p131-bridge-wave/index.html')
def numeric(vp,R,N=100000):
 # midpoint samples over normalized period; independent from analytic formula or app trapezoid
 y=[abs(vp*math.sin(math.tau*(i+.5)/N)) for i in range(N)]
 return [sum(y)/N,math.sqrt(sum(v*v for v in y)/N),sum(v*v/R for v in y)/N]
cases=[(12,50,100),(0,1,1),(30,1000,1),(.001,3,10000),(17.3,127,13.6)]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for vp,f,R in cases:
  for k,v in zip(['Vp','f','R'],[vp,f,R]):g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0 and g.locator('#pos').is_disabled();g.locator('#solve').click()
  mean,rms,power=numeric(vp,R)
  for i in [0,1,137,250,499,500,501,750,999,1000]:
   g.locator('#pos').fill(str(i));phi=i/1000;vin=0 if i in [0,500,1000] else vp*math.sin(math.tau*phi);out=abs(vin);state='D1, D4' if vin>0 else 'D2, D3' if vin<0 else '无电流'
   pt=g.locator('#point b').all_inner_texts();nums=g.locator('#stats b').all_inner_texts();print(vp,f,R,i,pt,nums)
   assert all(math.isclose(float(a),e,rel_tol=8e-6,abs_tol=1e-12) for a,e in zip(pt[:3],[vin,out,out/R])) and pt[3]==state
   assert all(math.isclose(float(a),e,rel_tol=8e-6,abs_tol=1e-12) for a,e in zip(nums[:3],[mean,rms,power]))
   assert nums[3]==(str(f*2) if vp else '无振荡')
   assert math.isclose(float(nums[4]),mean,rel_tol=1e-5,abs_tol=1e-10)
  assert g.locator('#wave polyline').count()==2 and g.locator('#current polyline').count()==1
  assert g.evaluate("Array.from(document.querySelectorAll('#wave text,#current text')).every(e=>{let b=e.getBBox();return b.x>=0&&b.x+b.width<=700})")
 g.locator('#R').fill('0');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#R').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 for k,v in zip(['Vp','f','R'],[12,50,100]):g.locator('#'+k).fill(str(v))
 g.locator('#solve').click();g.locator('#pos').fill('750');g.screenshot(path=str(Path(__file__).with_name('P131-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P131-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
