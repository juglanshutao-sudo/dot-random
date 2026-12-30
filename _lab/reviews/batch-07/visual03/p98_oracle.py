import os
import math,hashlib
from decimal import Decimal,localcontext
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p98-lens-rays/index.html')
def oracle(f,u,h):
 with localcontext() as c:
  c.prec=50
  f,u,h=map(lambda v:Decimal(str(v)),(f,u,h))
  m1=-h/f;m2=-h/u
  if f==u:return None,(float(m1),float(m2))
  x=h/(m2-m1);y=m2*x
  return [float(x),float(y/h),float(y)],(float(m1),float(m2))
cases=[(10,30,1),(10,5,1),(-10,30,1),(-2,1000,.01),(1,1,.2),(200,200,20),(12,12.0001,.5),(12,11.9999,.5),(1,1000,20),(-200,1,20)]
with sync_playwright() as s:
 b=s.chromium.launch(executable_path=os.environ.get('CHROME_BIN','/usr/bin/chromium'),args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':920});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for f,u,h in cases:
  for k,v in zip(['f','u','h'],[f,u,h]):g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0
  g.locator('#solve').click();want,slopes=oracle(f,u,h);stats=g.locator('#stats b').all_inner_texts();rows=g.locator('#result tr td:last-child').all_inner_texts();print(f,u,h,stats,want,rows)
  assert len(stats)==3 and len(rows)==6
  assert all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=1e-10) for x,y in zip(rows[2:4],slopes))
  if want is None:
   assert stats==['未定义']*3 and '平行' in g.locator('#status').inner_text()
   assert rows[4:]==['未定义','未定义']
  else:
   assert all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=1e-9) for x,y in zip(stats,want))
   assert math.isclose(float(rows[4]),want[2],rel_tol=8e-6,abs_tol=1e-9) and math.isclose(float(rows[5]),want[2],rel_tol=8e-6,abs_tol=1e-9)
   assert abs(float(rows[1]))<1e-8
   assert ('虚像' if want[0]<0 else '实像') in g.locator('#status').inner_text()
   assert ('正立' if want[1]>0 else '倒立') in g.locator('#status').inner_text()
   if abs(want[0])>4*max(u,abs(f)) or abs(want[2])>20*h:assert '绘图区外' in g.locator('#viewport').inner_text()
   else:assert '绘图区内' in g.locator('#viewport').inner_text()
  if max(h/u,h/abs(f))>.2:assert '近轴警告' in g.locator('#viewport').inner_text()
 g.locator('#f').fill('0');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('#f').fill('10');g.locator('#u').fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="virtual"]').click();g.screenshot(path=str(Path(__file__).with_name('P98-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P98-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
