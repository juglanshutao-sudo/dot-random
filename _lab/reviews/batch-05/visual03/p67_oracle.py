import os
import numpy as np,math,hashlib
from scipy.linalg import expm
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p67-dc-motor/index.html')
cases=[
 dict(R=2,L=.1,J=.02,b=.01,K=.1,V=12,T=.05,duration=2),
 dict(R=1,L=1,J=1,b=1,K=2,V=-8,T=1,duration=3),
 dict(R=2,L=1,J=1,b=0,K=1,V=5,T=-1,duration=5),
 dict(R=3,L=.2,J=.4,b=.3,K=0,V=4,T=.5,duration=4),
 dict(R=100,L=.001,J=.001,b=10,K=10,V=100,T=10,duration=.01),
 dict(R=.01,L=10,J=.001,b=0,K=.0001,V=100,T=10,duration=.01),
]
def oracle(c,t):
 R,L,J,b,K,V,T=[c[k] for k in ['R','L','J','b','K','V','T']]
 mat=np.array([[-R/L,-K/L,V/L],[K/J,-b/J,-T/J],[0,0,0]])
 a=expm(mat*t)@np.array([0,0,1])
 steady=np.linalg.solve(mat[:2,:2],-mat[:2,2])
 return steady,a[:2]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':900});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for c in cases:
  for k,v in c.items():g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0 and g.locator('#cursor').is_disabled()
  g.locator('#solve').click()
  assert g.locator('#stats b').count()==3
  assert g.evaluate("Array.from(document.querySelectorAll('#current text,#speed text')).every(el=>{let b=el.getBBox();return b.x>=0&&b.x+b.width<=700&&b.y>=0&&b.y+b.height<=215})")
  if c==cases[0]: assert g.locator('#current text').nth(6).text_content()=='0'
  for idx in [0,1,100,400,800]:
   g.locator('#cursor').fill(str(idx));t=idx*c['duration']/800
   ss,actual=oracle(c,t)
   vals=list(map(float,g.locator('#point b').all_inner_texts()))
   got=np.array(vals[1:3]);st=np.array(list(map(float,g.locator('#stats b').all_inner_texts()))[:2])
   print(c,idx,got,actual,'delta',got-actual)
   assert np.allclose(st,ss,rtol=8e-6,atol=2e-6)
   assert np.allclose(got,actual,rtol=2e-4,atol=1e-5),(c,idx,got,actual)
   pwr=list(map(float,g.locator('#power tr td:last-child').all_inner_texts()));assert abs(pwr[-1])<1e-4
 g.locator('#K').fill('0');g.locator('#b').fill('0');g.locator('#solve').click();assert '无效' in g.locator('#status').inner_text()
 g.locator('[data-preset=normal]').click();g.locator('#V').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset=normal]').click();g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P67-mobile.png')),full_page=True)
 assert not errors;assert all(x.startswith(('file:','blob:','data:')) for x in req)
 print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
