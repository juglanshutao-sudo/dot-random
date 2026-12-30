import os
import math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p99-opamp-rails/index.html')
cases=[
 dict(mode='inv',Ri=10,Rf=20,lo=-5,hi=5,offset=0,A=4),
 dict(mode='non',Ri=10,Rf=20,lo=-4,hi=5,offset=.5,A=2),
 dict(mode='inv',Ri=.1,Rf=1000,lo=-30,hi=.1,offset=-30,A=30),
 dict(mode='non',Ri=1000,Rf=.1,lo=-.1,hi=30,offset=30,A=30),
 dict(mode='inv',Ri=10,Rf=20,lo=-5,hi=5,offset=2.5,A=0),
 dict(mode='non',Ri=1,Rf=1,lo=-6,hi=8,offset=4,A=0),
 dict(mode='non',Ri=1,Rf=1,lo=-6,hi=8,offset=0,A=0),
]
def oracle(c,t):
 inv=c['mode']=='inv';R,F=c['Ri'],c['Rf'];g=-F/R if inv else 1+F/R
 vi=c['offset']+c['A']*math.sin(math.tau*(t%1));ideal=vi*g;vo=min(c['hi'],max(c['lo'],ideal));vp=0 if inv else vi
 # directly solve KCL: (vm-source)/R+(vm-vo)/F=0
 source=vi if inv else 0;vm=(source/R+vo/F)/(1/R+1/F)
 lo,hi=sorted((c['lo']/g,c['hi']/g));state='下限饱和' if ideal<c['lo']-1e-10 else '上限饱和' if ideal>c['hi']+1e-10 else '线性边界' if min(abs(ideal-c['lo']),abs(ideal-c['hi']))<1e-10 else '线性'
 return [vi,vo,vp,vm],[g,lo,hi,vp-vm],state
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for c in cases:
  for k,v in c.items():
   if k=='mode':g.locator('#mode').select_option(v)
   else:g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0 and g.locator('#phase').is_disabled()
  g.locator('#solve').click()
  for i in [0,53,100,200,300,400]:
   g.locator('#phase').fill(str(i));want,check,state=oracle(c,i/400);got=g.locator('#stats b').all_inner_texts();actual=list(map(float,g.locator('#checks b').all_inner_texts()));print(c,i,got,want,actual,check,state)
   assert got[-1]==state
   assert all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(got[:4],want))
   assert all(math.isclose(x,y,rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(actual,check))
   assert g.locator('#wave polyline').count()==3 and g.locator('#transfer polyline').count()==1
  assert g.evaluate("Array.from(document.querySelectorAll('#wave text,#transfer text')).every(e=>{let b=e.getBBox();return b.x>=0&&b.x+b.width<=700})")
 g.locator('#Ri').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#Ri').fill('10');g.locator('#Rf').fill('20');g.locator('#A').fill('4');g.locator('#solve').click()
 g.screenshot(path=str(Path(__file__).with_name('P99-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P99-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
