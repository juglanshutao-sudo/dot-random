import math,hashlib
from decimal import Decimal,localcontext
from pathlib import Path
from playwright.sync_api import sync_playwright
p=(Path(__file__).resolve().parents[4]/'p130-planar-resultant/index.html')
cases=[
 ([(2,1,3,4)],(0,0),0),
 ([(2,1,3,4)],(-4,5),13),
 ([(-2,0,0,-25),(2,0,0,25)],(19,-20),-2),
 ([(-2,0,25,0),(2,0,-25,0)],(-20,20),0),
 ([(0,0,0,0)],(0,0),-10000),
 ([(-20,20,1000,-1000),(20,-20,999,1000)],(20,20),10000),
 ([(0,0,1000,0),(1,1,-999.9999,0)],(0,0),100),
 ([(i-5,2-i,(-1)**i*(i+2),3*i-5) for i in range(10)],(-1.3,3.8),-3.2),
]
def oracle(forces,ref,couple):
 with localcontext() as c:
  c.prec=50; A,B=map(lambda x:Decimal(str(x)),ref);C=Decimal(str(couple));q=[tuple(Decimal(str(x)) for x in row) for row in forces]
  R,S=sum(r[2] for r in q),sum(r[3] for r in q);mo=sum(x*fy-y*fx for x,y,fx,fy in q)+C
  rows=[(fx,fy,(x-A)*fy-(y-B)*fx,x*fy-y*fx) for x,y,fx,fy in q];M=sum(r[2] for r in rows)+C;mag=(R*R+S*S).sqrt();kind='平衡' if mag==0 and M==0 else '纯力偶' if mag==0 else '合力及力矩'
  # solve two independent equations: displacement is perpendicular to force, cross moment fixed.
  if mag:line=[float(A+M*S/(R*R+S*S)),float(B-M*R/(R*R+S*S))]
  else:line=None
  return list(map(float,[R,S,mag,M])),float(mo),rows,line,kind
with sync_playwright() as s:
 b=s.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':980});errors=[];req=[];g.on('pageerror',lambda e:errors.append(str(e)));g.on('request',lambda r:req.append(r.url));g.goto(p.as_uri())
 for forces,ref,couple in cases:
  g.locator('[data-preset="normal"]').click()
  while g.locator('.part').count()>len(forces):g.locator('[data-remove]').last.click()
  while g.locator('.part').count()<len(forces):g.locator('#add').click()
  for i,row in enumerate(forces):
   for k,v in zip(['x','y','Fx','Fy'],row):g.locator('.part').nth(i).locator('[data-k='+k+']').fill(str(v))
  for k,v in zip(['rx','ry','couple'],[*ref,couple]):g.locator('#'+k).fill(str(v))
  assert g.locator('#stats b').count()==0;g.locator('#solve').click()
  stat,mo,rows,line,kind=oracle(forces,ref,couple);got=list(map(float,g.locator('#stats b').all_inner_texts()));ck=g.locator('#checks b').all_inner_texts();print(forces,ref,couple,got,stat,ck,kind)
  assert all(math.isclose(x,y,rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(got,stat))
  assert g.locator('#status').inner_text()==kind
  assert math.isclose(float(ck[0]),mo,rel_tol=8e-6,abs_tol=1e-8) and abs(float(ck[1]))<1e-8
  if line is None:assert ck[2:]==['未定义','未定义']
  else:assert all(math.isclose(float(x),y,rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(ck[2:],line))
  for i,r in enumerate(rows):
   a=g.locator('#result tr').nth(i).locator('td').all_inner_texts()[1:];assert all(math.isclose(float(x),float(y),rel_tol=8e-6,abs_tol=1e-8) for x,y in zip(a,r))
 g.locator('#rx').fill('20.1');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="normal"]').click();g.locator('[data-k=Fx]').first.fill('');g.locator('#solve').click();assert g.locator('#stats b').count()==0
 g.locator('[data-preset="normal"]').click();g.screenshot(path=str(Path(__file__).with_name('P130-desktop.png')),full_page=True);g.set_viewport_size({'width':390,'height':844});assert g.evaluate('document.documentElement.scrollWidth<=innerWidth');g.screenshot(path=str(Path(__file__).with_name('P130-mobile.png')),full_page=True)
 assert not errors and all(x.startswith(('file:','blob:','data:')) for x in req);print('SHA',hashlib.sha256(p.read_bytes()).hexdigest(),'PASS');b.close()
