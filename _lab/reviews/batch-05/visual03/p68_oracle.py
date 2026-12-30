import os
import math,hashlib
from pathlib import Path
from decimal import Decimal,localcontext
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p68-torsion-sections/index.html')
cases=[
 [(500,20,0,80,10)],
 [(100,30,0,80,20),(100,30,0,80,-10)],
 [(150,28,4,70,-12),(300,32,18,83,30),(170,20,0,55,-8)],
 [(40,1,.9,.1,10000),(5000,500,499.9,300,-10000)],
 [(30,30,0,20,0),(50,25,0,20,0)],
 [(2+i,30+i,0,50-i,(-1)**i*(i+1)) for i in range(8)],
]
def dec(x):return Decimal(str(x))
def oracle(parts):
 with localcontext() as c:
  c.prec=50
  pi=Decimal('3.1415926535897932384626433832795028841971693993751')
  rx=-sum(dec(q[4]) for q in parts)
  rows=[];x=Decimal(0);a=Decimal(0)
  for i,(L,D,d,G,T) in enumerate(parts):
   L,D,d,G,T=map(dec,(L,D,d,G,T));J=pi*(D**4-d**4)/32
   tint=sum(dec(q[4]) for q in parts[i:]);phi=tint*L/(G*J);a+=phi
   rows.append([i+1,float(J),float(tint),float(phi),float(phi*180/pi),float(a*180/pi)]);x+=L
  return rows,[float(a*180/pi),float(rx),0.]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':900});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for parts in cases:
  g.locator('[data-preset="steps"]').click()
  while g.locator('.part').count()>len(parts):g.locator('[data-remove]').last.click()
  while g.locator('.part').count()<len(parts):g.locator('#add').click()
  for i,part in enumerate(parts):
   for k,v in zip(['L','D','d','G','T'],part):g.locator('.part').nth(i).locator('[data-k='+k+']').fill(str(v))
  assert g.locator('#stats b').count()==0
  g.locator('#solve').click();rows,stats=oracle(parts)
  got=list(map(float,g.locator('#stats b').all_inner_texts()));tr=[]
  for i in range(g.locator('#result tr').count()):
   cells=g.locator('#result tr').nth(i).locator('td').all_inner_texts();tr.append([float(cells[0])]+list(map(float,cells[2:])))
  print(parts,got,stats,tr,rows)
  assert len(tr)==len(rows) and all(math.isclose(x,y,rel_tol=6e-6,abs_tol=1e-8) for a,b1 in zip(tr,rows) for x,y in zip(a,b1))
  assert len(got)==3 and all(math.isclose(x,y,rel_tol=6e-6,abs_tol=1e-8) for x,y in zip(got,stats))
  assert g.locator('#torque polyline').count()==1 and g.locator('#angle polyline').count()==1
 g.locator('[data-preset="steps"]').click();g.locator('[data-k=D]').first.fill('2.3');g.locator('[data-k=d]').first.fill('2.2');g.locator('#solve').click();print('valid .1 clearance decimal boundary status:',g.locator('#status').inner_text());print('valid .1 clearance decimal boundary stats count:',g.locator('#stats b').count());assert g.locator('#stats b').count()==3;g.locator('[data-k=d]').first.fill('2.20000000001');g.locator('#solve').click();assert '内径' in g.locator('#status').inner_text() and g.locator('#stats b').count()==0;print('near-but-invalid 2.20000000001 rejected')
 g.locator('[data-k=d]').first.fill('2.21');g.locator('#solve').click();assert '内径' in g.locator('#status').inner_text() and g.locator('#stats b').count()==0
 g.locator('[data-preset="steps"]').click();g.locator('[data-k=T]').first.fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="hollow"]').click();g.screenshot(path=str(Path(__file__).with_name('P68-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P68-mobile.png')),full_page=True)
 assert not errors;assert all(x.startswith(('file:','blob:','data:')) for x in req)
 print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'core PASS');b.close()
