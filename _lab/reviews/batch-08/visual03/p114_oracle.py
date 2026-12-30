import os
import math,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p114-rope-block/index.html')
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':920});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for mode,n in [('fixed',1),('two',2),('four',4)]:
  g.locator('#mode').select_option(mode);base=None
  for weight in [0,123.45,10000]:
   for pull in [0,.3,2.5,4]:
    g.locator('#W').fill(str(weight));g.locator('#pull').fill(str(pull));assert g.locator('#stats b').count()==0
    g.locator('#solve').click();v=list(map(float,g.locator('#stats b').all_inner_texts()));r=list(map(float,g.locator('#result tr td:last-child').all_inner_texts()))
    # derive lift from length conservation and tension from virtual work.
    lift=pull/n;tension=weight/n;work=weight*lift
    want=[n,tension,lift,n];want2=[lift,pull,pull,0,0,work,work]
    assert all(math.isclose(a,b,rel_tol=6e-6,abs_tol=1e-8) for a,b in zip(v,want));assert all(math.isclose(a,b,rel_tol=6e-6,abs_tol=1e-8) for a,b in zip(r,want2))
    # browser-rendered rope length in px: one continuous path, arc count, exact constant length across displacement.
    path=g.locator('#rig path[stroke="#98653a"][stroke-width="4"]');assert path.count()==1
    d=path.get_attribute('d');length=path.evaluate('e=>e.getTotalLength()');assert d.count('A')==(1 if n==1 else n)
    if base is None:base=length
    assert math.isclose(length,base,abs_tol=.002),(mode,pull,length,base)
    assert g.locator('#fbd text').evaluate_all('(a)=>a.map(e=>e.textContent)').count('T')==n
    print(mode,weight,pull,v,r,'rope actual px',length)
 g.locator('#W').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#W').fill('10000.1');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#W').fill('400');g.locator('#pull').fill('2');g.locator('#solve').click();g.screenshot(path=str(Path(__file__).with_name('P114-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P114-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
